Write-Host "Starting StudyTranscriber Local Development Environment..." -ForegroundColor Cyan

# Check if Python is installed
if (-not (Get-Command "python" -ErrorAction SilentlyContinue)) {
    Write-Host "Error: Python is not installed or not in PATH." -ForegroundColor Red
    exit 1
}

# Check if Node is installed
if (-not (Get-Command "npm" -ErrorAction SilentlyContinue)) {
    Write-Host "Error: Node.js (npm) is not installed or not in PATH." -ForegroundColor Red
    exit 1
}

# Start Backend
Write-Host "Starting FastAPI Backend..." -ForegroundColor Green
$backendProcess = Start-Process -FilePath "cmd.exe" -ArgumentList "/k if not exist venv (python -m venv venv) && .\venv\Scripts\activate && pip install -r apps\api\requirements.txt && uvicorn apps.api.main:app --reload --port 8000" -PassThru

# Start Frontend
Write-Host "Starting Next.js Frontend..." -ForegroundColor Green
$frontendProcess = Start-Process -FilePath "cmd.exe" -ArgumentList "/k cd apps\web && npm install && npm run dev" -PassThru

Write-Host "=========================================" -ForegroundColor Yellow
Write-Host "Backend API running at: http://localhost:8000" -ForegroundColor White
Write-Host "Frontend running at:    http://localhost:3000" -ForegroundColor White
Write-Host "=========================================" -ForegroundColor Yellow
Write-Host "Press any key to close this script (API and Web servers will remain open in new windows)." -ForegroundColor Gray

$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
