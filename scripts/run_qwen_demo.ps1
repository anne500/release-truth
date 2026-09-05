$ErrorActionPreference = "Stop"

Write-Host "ReleaseTruth - local Ollama/Qwen thesis demo"

if (-not (Test-Path ".\.venv")) {
    py -m venv .venv
}

& .\.venv\Scripts\Activate.ps1
python -m pip install -r .\requirements-dev.txt

$model = "qwen3.5:4b"
$models = ollama list 2>$null | Out-String
if ($models -notmatch [regex]::Escape($model)) {
    Write-Host "Pulling $model ..."
    ollama pull $model
}

Write-Host "`n1/3 Deterministic safety baseline"
python .\src\release_truth_agent.py `
    --provider ollama `
    --decision-mode deterministic `
    --evidence .\evidence\sample_hydradb_results.json

Write-Host "`n2/3 Guarded Ollama/Qwen verdict"
python .\src\release_truth_agent.py `
    --provider ollama `
    --decision-mode guarded `
    --evidence .\evidence\sample_hydradb_results.json

Write-Host "`n3/3 Deterministic tests"
pytest -q
