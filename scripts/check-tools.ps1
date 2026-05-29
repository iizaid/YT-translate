Write-Host "Checking Tools for StudyTranscriber Local..." -ForegroundColor Cyan
Write-Host "-------------------------------------------"

# 1. Python
if (Get-Command "python" -ErrorAction SilentlyContinue) {
    $pyVer = python --version
    Write-Host "[OK] Python is installed: $pyVer" -ForegroundColor Green
} else {
    Write-Host "[FAIL] Python is missing. Please install Python 3.9+." -ForegroundColor Red
}

# 2. Node.js
if (Get-Command "node" -ErrorAction SilentlyContinue) {
    $nodeVer = node --version
    Write-Host "[OK] Node.js is installed: $nodeVer" -ForegroundColor Green
} else {
    Write-Host "[FAIL] Node.js is missing. Please install Node.js 18+." -ForegroundColor Red
}

# 3. FFmpeg
if (Get-Command "ffmpeg" -ErrorAction SilentlyContinue) {
    Write-Host "[OK] FFmpeg is in PATH." -ForegroundColor Green
} elseif (Test-Path "..\tools\ffmpeg\ffmpeg.exe") {
    Write-Host "[OK] FFmpeg found in tools/ffmpeg." -ForegroundColor Green
} else {
    Write-Host "[WARN] FFmpeg is missing. Required for audio extraction." -ForegroundColor Yellow
}

# 4. Ollama
if (Get-Command "ollama" -ErrorAction SilentlyContinue) {
    $ollamaVer = ollama --version
    Write-Host "[OK] Ollama is installed: $ollamaVer" -ForegroundColor Green
} else {
    Write-Host "[WARN] Ollama is missing. Required for study notes generation." -ForegroundColor Yellow
}

# 5. whisper.cpp
if (Test-Path "..\tools\whisper-cpp\main.exe") {
    Write-Host "[OK] whisper.cpp executable found." -ForegroundColor Green
} else {
    Write-Host "[WARN] whisper.cpp executable (main.exe) not found in tools/whisper-cpp." -ForegroundColor Yellow
}

# 6. yt-dlp (optional)
if (Get-Command "yt-dlp" -ErrorAction SilentlyContinue) {
    Write-Host "[OK] yt-dlp is in PATH." -ForegroundColor Green
} elseif (Test-Path "..\tools\yt-dlp\yt-dlp.exe") {
    Write-Host "[OK] yt-dlp found in tools/yt-dlp." -ForegroundColor Green
} else {
    Write-Host "[INFO] yt-dlp not found. URL feature will be disabled." -ForegroundColor Gray
}

Write-Host "-------------------------------------------"
Write-Host "Check complete." -ForegroundColor Cyan
