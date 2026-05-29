from fastapi import APIRouter

router = APIRouter()

# In a real implementation, this would interact with the app_settings table in SQLite.
# For Phase 1, we just return a stub.

@router.get("/")
def get_settings():
    return {
        "ffmpeg_path": "tools/ffmpeg/ffmpeg.exe",
        "whisper_path": "tools/whisper-cpp/main.exe",
        "models_path": "models/whisper",
        "ollama_url": "http://localhost:11434",
        "default_language": "ar",
        "default_mode": "balanced",
        "enable_url_input": False
    }
