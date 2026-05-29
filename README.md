# StudyTranscriber Local

This tool is designed for private personal study. It does not use paid transcription APIs and does not upload your files to external servers.

## Features
- 100% Free and Local.
- Transcribes English and Arabic audio/video locally using whisper.cpp.
- Generates study notes, chapter breakdowns, and flashcards using Ollama locally.
- Stores metadata using SQLite.
- Fully private - your files never leave your computer.
- Exports to TXT, MD, SRT, VTT, JSON.
- URL input (optional, for allowed personal educational use only).

## Tech Stack
- Frontend: Next.js, React, Tailwind CSS, TypeScript
- Backend: Python, FastAPI, SQLite
- AI & Tools: whisper.cpp, Ollama, FFmpeg, yt-dlp

## Local-Only Promise
Please see [docs/LOCAL_ONLY_POLICY.md](docs/LOCAL_ONLY_POLICY.md) for details.

## Setup Instructions (Windows)
See [docs/SETUP_WINDOWS.md](docs/SETUP_WINDOWS.md) for detailed step-by-step instructions.

### Prerequisites
1. Python 3.9+
2. Node.js 18+
3. FFmpeg
4. whisper.cpp executable
5. Ollama

### How to Run
1. Start the backend API:
   ```bash
   cd apps/api
   pip install -r requirements.txt
   uvicorn main:app --reload --port 8000
   ```
2. Start the frontend web app:
   ```bash
   cd apps/web
   npm install
   npm run dev
   ```

### Troubleshooting
Check `data/logs` for detailed execution logs. Ensure your whisper models are placed inside `models/whisper`.
