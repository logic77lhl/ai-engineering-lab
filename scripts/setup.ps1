param(
    [switch]$SkipPyTorch
)

$ErrorActionPreference = "Stop"
$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Push-Location $repositoryRoot

function Invoke-Checked {
    param(
        [Parameter(Mandatory = $true)][string]$Step,
        [Parameter(Mandatory = $true)][scriptblock]$Command
    )

    & $Command
    if ($LASTEXITCODE -ne 0) {
        throw "$Step failed with exit code $LASTEXITCODE."
    }
}

try {
    if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
        throw "uv is required. Install it from https://docs.astral.sh/uv/getting-started/installation/ and rerun this script."
    }

    Invoke-Checked "Install Python 3.13" { uv python install 3.13 }

    $syncArguments = @("sync", "--locked", "--group", "notebooks", "--extra", "web")
    if (-not $SkipPyTorch) {
        $syncArguments += @("--extra", "pytorch")
    }
    Invoke-Checked "Sync main environment" { uv @syncArguments }

    Invoke-Checked "Create Tokenizers v1 environment" { uv venv --python 3.13 .venv-v1 }
    $v1Python = Join-Path $repositoryRoot ".venv-v1\Scripts\python.exe"
    Invoke-Checked "Sync Tokenizers v1 environment" {
        uv pip sync --python $v1Python requirements-tokenizers-v1.lock
    }
    Invoke-Checked "Register Tokenizers v1 Jupyter kernel" {
        & $v1Python -m ipykernel install --user --name "tokenizers-v1" --display-name "Python (tokenizers v1)"
    }
    Invoke-Checked "Verify Tokenizers v1" {
        & $v1Python -c "import tokenizers; assert tokenizers.__version__ == '1.0.0-rc.6'; print('tokenizers', tokenizers.__version__)"
    }

    $runArguments = @("run", "--locked", "--group", "notebooks", "--extra", "web")
    if (-not $SkipPyTorch) {
        $runArguments += @("--extra", "pytorch")
    }
    $smokeTest = "import datasets, fastapi, huggingface_hub, ipykernel, nbformat, numpy, transformers; print('main environment imports: OK')"
    if (-not $SkipPyTorch) {
        $smokeTest += "; import torch; print('torch', torch.__version__)"
    }
    Invoke-Checked "Verify main Python environment" {
        uv @runArguments python -c $smokeTest
    }
    Invoke-Checked "Run full-stack tests" {
        uv @runArguments python -m unittest discover -s fullstack_demo/tests -v
    }

    if (Get-Command node -ErrorAction SilentlyContinue) {
        Invoke-Checked "Check browser JavaScript" { node --check fullstack_demo\static\app.js }
    }

    Write-Host "Setup complete. Open this folder in VS Code and run the notebooks."
    if ($SkipPyTorch) {
        Write-Host "PyTorch was skipped; install it with: uv sync --locked --group notebooks --extra pytorch"
    }
}
finally {
    Pop-Location
}
