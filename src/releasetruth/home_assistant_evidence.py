"""Read-only adapter for the bounded Home Assistant Actions evidence format.

No network access, policy edits, issue status inference or delivery approval.
"""
from __future__ import annotations

from datetime import datetime
import re

from .research_policy import ResearchBundle, Snapshot, utc_time

SCHEMA = "ha-actions-evidence-v1"
CASES = {
    "anne500/home-assistant-bri-demo": (
        ".github/workflows/bri-multi-agent.yml",
        {"Integration Agent (Repo & Config Checks)", "Build Agent (Compile & Dependencies)",
         "Test Agent (Pytest)", "Release Agent (Simulated Packaging)",
         "Policy Agent (Branch & Result Checks)", "Agent Analysis (Metrics & Recommendations)"},
        "Test Agent (Pytest)",
        {"build-agent-artifacts", "test-agent-artifacts", "release-agent-artifacts",
         "policy-agent-artifacts", "agent-analysis"},
    ),
    "anne500/home-assistant-bri-config-demo": (
        ".github/workflows/demo2-ci.yml", {"lint-and-test"}, "lint-and-test", set(),
    ),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_candidate(candidate):
    """Check the captured first-attempt successful-run format, not authenticity."""
    repo = candidate["repository"]
    require(repo in CASES, "Unsupported repository")
    workflow, expected_jobs, test_name, expected_artifacts = CASES[repo]
    run = candidate["run"]
    sha = run["head_sha"]
    require(re.fullmatch(r"[0-9a-f]{40}", sha) is not None, "Invalid commit SHA")
    require(candidate["release_candidate_id"] == f"{repo}@{sha}", "Release/commit mismatch")
    require(candidate["release_kind"] == "research_candidate_not_published_release"
            and candidate["published_releases_returned"] == 0, "Unsupported release scope")
    require(run["path"] == workflow and type(run["id"]) is int and run["id"] > 0
            and type(run["workflow_id"]) is int and run["workflow_id"] > 0
            and run["run_attempt"] == 1 and run["status"] == "completed"
            and run["conclusion"] == "success", "Unsupported run identity or outcome")
    base = f"https://github.com/{repo}/actions/runs/{run['id']}"
    require(run["html_url"] == base, "Run URL mismatch")
    created, started, updated = (utc_time(run[k]) for k in ("created_at", "run_started_at", "updated_at"))
    require(created <= started <= updated, "Run timestamps out of order")
    jobs = candidate["jobs"]
    require(len(jobs) == len(expected_jobs) and {j["name"] for j in jobs} == expected_jobs
            and len({j["id"] for j in jobs}) == len(jobs), "Missing or duplicate jobs")
    for job in jobs:
        require(job["head_sha"] == sha and job["run_id"] == run["id"]
                and job["run_attempt"] == run["run_attempt"]
                and job["html_url"] == f"{base}/job/{job['id']}", "Job identity mismatch")
        require(job["status"] == "completed" and job["conclusion"] == "success",
                "Job did not succeed")
        require(started <= utc_time(job["started_at"]) <= utc_time(job["completed_at"]) <= updated,
                "Job timestamps out of order")
    test = candidate["test_evidence"]
    job = next(j for j in jobs if j["name"] == test_name)
    require(test["job_id"] == job["id"] and test["job_url"] == job["html_url"], "Test job mismatch")
    summaries = []
    for line in test["log_lines"]:
        timestamp, message = line.split(" ", 1)
        require(utc_time(job["started_at"]) <= utc_time(timestamp) <= utc_time(job["completed_at"]),
                "Log timestamp outside test job")
        match = re.fullmatch(r"(\d+) passed in \d+(?:\.\d+)?s", message)
        if match:
            summaries.append(int(match.group(1)))
    require(type(test["passed"]) is int and test["passed"] > 0
            and summaries and summaries[-1] == test["passed"], "Missing or inconsistent test summary")
    steps = {s["name"]: s["conclusion"] for s in job["steps"]}
    if test_name == "Test Agent (Pytest)":
        require(steps.get("Run pytest") == "success"
                and steps.get("Install test dependencies and verify advisory baseline") == "success"
                and type(test["security_passed"]) is int and 0 < test["security_passed"] <= test["passed"]
                and summaries == [test["security_passed"], test["passed"]], "Security/test outcome mismatch")
    else:
        require(steps.get("Run tests") == "success" and steps.get("Lint YAML") == "success"
                and test["security_passed"] is None and summaries == [test["passed"]], "Configuration outcome mismatch")
    artifacts = candidate["artifacts"]
    require(len(artifacts) == len(expected_artifacts)
            and {a["name"] for a in artifacts} == expected_artifacts
            and len({a["id"] for a in artifacts}) == len(artifacts), "Missing or duplicate artifact metadata")
    require(candidate["artifact_bytes_independently_verified"] is False, "Artifact byte verification not established")
    for artifact in artifacts:
        link = artifact["workflow_run"]
        require(link["id"] == run["id"] and link["head_sha"] == sha
                and link["head_branch"] == run["head_branch"], "Artifact run/commit mismatch")
        require(re.fullmatch(r"sha256:[0-9a-f]{64}", artifact["digest"]) is not None
                and artifact["size_in_bytes"] > 0, "Invalid artifact metadata")
        require(artifact["archive_download_url"] ==
                f"https://api.github.com/repos/{repo}/actions/artifacts/{artifact['id']}/zip", "Artifact URL mismatch")
        require(started <= utc_time(artifact["created_at"]) <= utc_time(artifact["updated_at"]) <= updated
                and utc_time(artifact["expires_at"]) > utc_time(artifact["created_at"]), "Artifact timestamps out of order")
        require(artifact["expired"] is False, "Artifact expired at capture")
    return max(utc_time(j["completed_at"]) for j in jobs).isoformat()


def build_bundle(document, candidate, *, as_of):
    """Map actual CI evidence to existing policy; never synthesize Linear."""
    require(document["schema_version"] == SCHEMA and candidate in document["snapshots"],
            "Unknown evidence format or candidate")
    observed = validate_candidate(candidate)
    run = candidate["run"]
    item = f"actions-workflow:{run['workflow_id']}"
    record = Snapshot(
        source_system="github",
        source_record_id=f"actions:{run['id']}:attempt:{run['run_attempt']}",
        release_id=candidate["release_candidate_id"],
        item_id=item,
        status=run["conclusion"], priority="not_assessed", observed_at=observed,
        supporting_text=(f"GitHub Actions run {run['html_url']}; tested commit {run['head_sha']}; "
                         f"{candidate['test_evidence']['passed']} tests passed; "
                         "CI success is not issue closure or delivery approval."),
    )
    return ResearchBundle(release_id=record.release_id, expected_item_ids=[item],
                          as_of=as_of, results=[record])
