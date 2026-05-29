import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apps.api.database import engine, Base
from apps.api.routes import tools, settings, jobs
import apps.api.models as models

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="StudyTranscriber Local API",
    description="Backend API for local study transcription and Ollama integration.",
    version="0.1.0",
)

# CORS config
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For local dev, allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tools.router, prefix="/tools", tags=["tools"])
app.include_router(settings.router, prefix="/settings", tags=["settings"])
app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])

@app.get("/")
def read_root():
    return {"message": "StudyTranscriber Local API is running."}
