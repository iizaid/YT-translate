import os
import aiofiles
from fastapi import UploadFile
from apps.api.utils.safe_files import sanitize_filename

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
UPLOADS_DIR = os.path.join(BASE_DIR, "data", "uploads")

async def save_upload_file(upload_file: UploadFile, job_id: str) -> str:
    """
    Saves an uploaded file to the local data/uploads directory.
    Returns the absolute path to the saved file.
    """
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    
    original_filename = upload_file.filename or "unknown.bin"
    safe_name = sanitize_filename(original_filename)
    
    # Prepend the job_id to ensure uniqueness
    unique_filename = f"{job_id}_{safe_name}"
    file_path = os.path.join(UPLOADS_DIR, unique_filename)
    
    # Save the file asynchronously
    async with aiofiles.open(file_path, 'wb') as out_file:
        content = await upload_file.read()
        await out_file.write(content)
        
    return file_path
