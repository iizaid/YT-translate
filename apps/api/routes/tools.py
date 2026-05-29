from fastapi import APIRouter
import shutil
import os

router = APIRouter()

# Helper function to check if a command exists
def is_tool_installed(name: str) -> bool:
    return shutil.which(name) is not None

@router.get("/status")
def get_tools_status():
    
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    
    ffmpeg_system = is_tool_installed("ffmpeg")
    ffmpeg_local = os.path.exists(os.path.join(BASE_DIR, "tools", "ffmpeg", "ffmpeg.exe")) or os.path.exists(os.path.join(BASE_DIR, "tools", "ffmpeg", "ffmpeg"))
    
    whisper_local = os.path.exists(os.path.join(BASE_DIR, "tools", "whisper-cpp", "main.exe")) or os.path.exists(os.path.join(BASE_DIR, "tools", "whisper-cpp", "main"))
    
    ytdlp_system = is_tool_installed("yt-dlp")
    ytdlp_local = os.path.exists(os.path.join(BASE_DIR, "tools", "yt-dlp", "yt-dlp.exe")) or os.path.exists(os.path.join(BASE_DIR, "tools", "yt-dlp", "yt-dlp"))

    ollama_system = is_tool_installed("ollama")
    
    return {
        "ffmpeg": {
            "installed": ffmpeg_system or ffmpeg_local,
            "type": "system" if ffmpeg_system else "local" if ffmpeg_local else "missing"
        },
        "whisper_cpp": {
            "installed": whisper_local,
            "type": "local" if whisper_local else "missing"
        },
        "yt_dlp": {
            "installed": ytdlp_system or ytdlp_local,
            "type": "system" if ytdlp_system else "local" if ytdlp_local else "missing"
        },
        "ollama": {
            "installed": ollama_system,
            "type": "system" if ollama_system else "missing"
        }
    }
