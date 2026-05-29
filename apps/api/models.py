from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from apps.api.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    title = Column(String, nullable=False)
    input_type = Column(String, nullable=False) # file_video, file_audio, url
    source_path = Column(String, nullable=True)
    source_url = Column(String, nullable=True)
    original_filename = Column(String, nullable=True)
    language = Column(String, nullable=False) # en, ar, auto_ar_en
    transcription_mode = Column(String, nullable=False) # fast, balanced, accurate
    whisper_model = Column(String, nullable=False)
    status = Column(String, default="created") 
    # created, validating, downloading, extracting_audio, transcribing, processing_transcript, exporting, ready, generating_study_notes, completed, failed, cancelled
    progress = Column(Integer, default=0)
    current_step = Column(String, default="Preparing")
    error_message = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)

    files = relationship("JobFile", back_populates="job", cascade="all, delete")

class JobFile(Base):
    __tablename__ = "job_files"

    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    job_id = Column(String, ForeignKey("jobs.id", ondelete="CASCADE"))
    file_type = Column(String, nullable=False)
    # upload, audio_wav, raw_json, raw_txt, raw_md, raw_srt, raw_vtt, edited_json, study_notes_md, logs
    path = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    job = relationship("Job", back_populates="files")

class AppSettings(Base):
    __tablename__ = "app_settings"

    key = Column(String, primary_key=True, index=True)
    value = Column(String, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
