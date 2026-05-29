from sqlalchemy.orm import Session
from apps.api.models import Job, JobFile
from typing import Optional

def create_job(
    db: Session,
    title: str,
    input_type: str,
    language: str,
    transcription_mode: str,
    whisper_model: str,
    source_path: Optional[str] = None,
    source_url: Optional[str] = None,
    original_filename: Optional[str] = None
) -> Job:
    
    db_job = Job(
        title=title,
        input_type=input_type,
        source_path=source_path,
        source_url=source_url,
        original_filename=original_filename,
        language=language,
        transcription_mode=transcription_mode,
        whisper_model=whisper_model,
        status="created",
        progress=0,
        current_step="Prepared"
    )
    
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    
    # Log the upload file if provided
    if source_path:
        db_job_file = JobFile(
            job_id=db_job.id,
            file_type="upload",
            path=source_path
        )
        db.add(db_job_file)
        db.commit()
        db.refresh(db_job)
        
    return db_job

def get_all_jobs(db: Session):
    return db.query(Job).order_by(Job.created_at.desc()).all()

def get_job_by_id(db: Session, job_id: str) -> Optional[Job]:
    return db.query(Job).filter(Job.id == job_id).first()
