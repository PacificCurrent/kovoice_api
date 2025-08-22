import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="KoVoice API v1")

origins = os.getenv("CORS_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

from app.routers import health, upload, lyrics
app.include_router(health.router, prefix="/v1")
app.include_router(upload.router, prefix="/v1")
app.include_router(lyrics.router, prefix="/v1")