# Setup Instructions for Windows

StudyTranscriber Local relies on multiple local tools. Follow these steps carefully to set up your environment.

## 1. Install System Requirements
- **Python 3.9+**: Download from python.org. Check "Add Python to PATH" during installation.
- **Node.js 18+**: Download from nodejs.org.

## 2. Setup External Tools
Download these tools and place them in the correct directories within this project, or ensure they are accessible in your system PATH.

### FFmpeg (Required)
Used for converting video/audio files to WAV format for transcription.
- Download a Windows build (e.g., from gyan.dev).
- Extract and copy `ffmpeg.exe` to `tools/ffmpeg/ffmpeg.exe`, or add it to your system PATH.

### whisper.cpp (Required)
Used for local offline transcription.
- Go to the [whisper.cpp releases page](https://github.com/ggerganov/whisper.cpp/releases) on GitHub.
- Download the latest Windows pre-compiled binary (e.g., `whisper-bin-x64.zip`).
- Extract it and place `main.exe` in `tools/whisper-cpp/main.exe`.

### Whisper Models (Required)
You need to download model files (`.bin`) for `whisper.cpp`.
- Download models from the [ggml HuggingFace repository](https://huggingface.co/ggerganov/whisper.cpp).
- Suggested models: `ggml-base.bin`, `ggml-small.bin`, `ggml-small.en.bin`.
- Place the downloaded models in the `models/whisper/` directory.

### Ollama (Required for Study Notes)
- Download and install [Ollama](https://ollama.com/download/windows).
- Open a terminal and pull a lightweight model: `ollama run qwen2.5:3b` or `ollama run llama3.2:3b`.

### yt-dlp (Optional, for URL ingestion)
- Download `yt-dlp.exe` from its official GitHub releases.
- Place it in `tools/yt-dlp/yt-dlp.exe`, or add it to your PATH.

## 3. Verify Setup
Run the included verification script:
```powershell
cd scripts
.\check-tools.ps1
```

## 4. Run the Application
You can use the provided quick-start script:
```powershell
cd scripts
.\dev-start.ps1
```
This will open two terminal windows: one for the FastAPI backend (port 8000) and one for the Next.js frontend (port 3000).

Navigate to `http://localhost:3000` in your web browser.
