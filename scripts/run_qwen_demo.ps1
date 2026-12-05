$ErrorActionPreference = "Stop"

Write-Host "ReleaseTruth - local Ollama/Qwen thesis demo"

if (-not (Test-Path ".\.venv")) {
    py -m venv .venv
}

& .\.venv\Scripts\Activate.ps1
python -m pip install -r .\requirements-dev.txt
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed." }

$model = "qwen3.5:4b"
$models = ollama list 2>$null | Out-String
if ($models -notmatch [regex]::Escape($model)) {
    Write-Host "Pulling $model ..."
    ollama pull $model
    if ($LASTEXITCODE -ne 0) { throw "Ollama model pull failed." }
}

# Thesis demo defaults: keep reasoning concise and tolerate CPU-only cold starts.
$env:OLLAMA_MODEL = $model
$env:OLLAMA_THINK = "false"
$env:OLLAMA_TIMEOUT_SECONDS = "300"
$env:OLLAMA_NUM_PREDICT = "512"
$env:OLLAMA_KEEP_ALIVE = "10m"

Write-Host "`nWarming Ollama model (thinking disabled)..."
$warmBody = @{
    model = $model
    messages = @(@{ role = "user"; content = "Return exactly READY" })
    stream = $false
    think = $false
    keep_alive = "10m"
    options = @{ temperature = 0; num_predict = 16 }
} | ConvertTo-Json -Depth 5

$warm = Invoke-RestMethod `
    -Uri "http://localhost:11434/api/chat" `
    -Method Post `
    -ContentType "application/json" `
    -Body $warmBody `
    -TimeoutSec 300

Write-Host "Ollama warm-up response: $($warm.message.content)"

Write-Host "`n1/3 Deterministic safety baseline"
python .\src\release_truth_agent.py `
    --provider ollama `
    --decision-mode deterministic `
    --evidence .\evidence\linked_hydradb_results.json
if ($LASTEXITCODE -ne 0) { throw "Deterministic baseline failed." }

Write-Host "`n2/3 Guarded Ollama/Qwen verdict"
python .\src\release_truth_agent.py `
    --provider ollama `
    --decision-mode guarded `
    --evidence .\evidence\linked_hydradb_results.json
if ($LASTEXITCODE -ne 0) { throw "Guarded Ollama/Qwen run failed." }

Write-Host "`n3/3 Deterministic tests"
pytest -q
if ($LASTEXITCODE -ne 0) { throw "Tests failed." }
