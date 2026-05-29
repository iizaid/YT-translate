from fastapi import APIRouter, Depends, UploadFile, Form, File, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from apps.api.database import get_db
from apps.api.schemas import JobResponse
from apps.api.services import job_service, storage_service

router = APIRouter()

@router.post("/", response_model=JobResponse)
async def create_job_route(
    background_tasks: BackgroundTasks,
    title: str = Form(...),
    input_type: str = Form(...), # file_video, file_audio, url
    language: str = Form(...),
    transcription_mode: str = Form(...),
    whisper_model: str = Form(...),
    file: Optional[UploadFile] = File(None),
    source_url: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    # Validate languages constraints
    if language not in ["en", "ar", "auto_ar_en"]:
        raise HTTPException(status_code=400, detail="Unsupported language. Must be en, ar, or auto_ar_en")
        
    # Validate file presence based on input_type
    if input_type in ["file_video", "file_audio"]:
        if not file:
            raise HTTPException(status_code=400, detail="File is required for file_video or file_audio input_type")
        
    if input_type == "url" and not source_url:
        raise HTTPException(status_code=400, detail="URL is required for url input_type")

    source_path = None
    original_filename = None

    # Step 1: Create a Job ID locally to prepend to files
    # But wait, Job ID is auto-generated in DB. Let's create the job first, then update it.
    
    # Initial DB Create
    db_job = job_service.create_job(
        db=db,
        title=title,
        input_type=input_type,
        language=language,
        transcription_mode=transcription_mode,
        whisper_model=whisper_model,
        source_url=source_url,
        original_filename=file.filename if file else None
    )

    # Step 2: Save the file if there's one
    if file:
        source_path = await storage_service.save_upload_file(file, db_job.id)
        # Update Job with the saved path
        db_job.source_path = source_path
        db.commit()
        db.refresh(db_job)

        # Log it as a job file
        from apps.api.models import JobFile
        db_job_file = JobFile(
            job_id=db_job.id,
            file_type="upload",
            path=source_path
        )
        db.add(db_job_file)
        db.commit()

    return db_job

@router.get("/", response_model=List[JobResponse])
def get_jobs_route(db: Session = Depends(get_db)):
    return job_service.get_all_jobs(db)

@router.get("/{job_id}", response_model=JobResponse)
def get_job_route(job_id: str, db: Session = Depends(get_db)):
    job = job_service.get_job_by_id(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
