# ReleaseTruth — Submission Checklist

## Required items

- [x] Working local prototype
  - Command: `python src/release_truth_agent.py --offline evidence/sample_hydradb_results.json`
  - Expected result: `CRITICAL / NO-GO`
- [x] Public source repository
  - Repository: `https://github.com/anne500/release-truth`
- [x] Detailed project description
  - File: `docs/PROJECT_DESCRIPTION.md`
- [x] Pitch deck
  - File supplied separately as `ReleaseTruth_AI_Hackathon_Pitch.pptx`
- [x] Three-minute pitch script
  - File: `docs/PITCH_SCRIPT_3_MIN.md`

## Demo evidence to attach

- [x] Local PowerShell prototype output
- [x] HydraDB cross-source contradiction screenshot
- [x] Linear `REL-6` Done/Urgent screenshot
- [x] GitHub open release-blocker evidence
- [x] RocketRide pipeline screenshot
- [x] RocketRide PowerShell webhook test

## Submission summary

**Project name:** ReleaseTruth

**Tagline:** Do not trust a release status until the evidence agrees across systems.

**Problem:** Linear may say a release is Done while GitHub still shows incomplete implementation and an open release blocker.

**Solution:** ReleaseTruth joins Linear and GitHub evidence through HydraDB, applies a structured release-risk decision layer, and returns a GO/NO-GO recommendation. RocketRide provides the webhook workflow entry point, Pipeshift is the model-serving adapter, and InsForge defines the agent intent and evidence policy.

**Demonstrated result:**

```text
Linear: Done / Urgent
GitHub: Open / Release blocker
Release risk: CRITICAL
Recommendation: NO-GO
```

## Honest implementation status

- HydraDB cross-source retrieval: working
- Local decision agent: working
- RocketRide webhook: deployed and tested
- Pipeshift adapter: implemented; live model endpoint not completed
- InsForge intent profile: included; live runtime not completed
- Fully connected end-to-end hosted workflow: not completed

## Late-submission note

The project was completed after the live demo deadline. It is being submitted for completeness and review, with the working and partial components clearly identified.
