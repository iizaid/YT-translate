from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Enums aren't strictly required by Pydantic but are good for validation.
# We'll stick to strings for simplicity, matching the constraints.

class JobFileResponse(BaseModel):
    id: str
    job_id: str
    file_type: str
    path: str
    created_at: datetime

    class Config:
        orm_mode = True

class JobResponse(BaseModel):
    id: str
    title: str
    input_type: str
    source_path: Optional[str] = None
    source_url: Optional[str] = None
    original_filename: Optional[str] = None
    language: str
    transcription_mode: str
    whisper_model: str
    status: str
    progress: int
    current_step: str
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    
    files: List[JobFileResponse] = []

    class Config:
        orm_mode = True
