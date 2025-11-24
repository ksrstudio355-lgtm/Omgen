from fastapi import FastAPI, APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse
from app.core.video_processor import generate_video_from_prompt
from app.db.database import SessionLocal
from app.db.crud import save_video_metadata, get_video_by_id, list_videos
from app.schemas.video import VideoCreateRequest, VideoResponse

import uuid
import os

router = APIRouter()

UPLOAD_DIR = "data/uploads"
GENERATED_DIR = "data/generated"

@router.post("/generate/text", response_model=VideoResponse)
async def generate_video_from_text(prompt: str = Form(...)):
    """Generate video from text prompt"""
    video_id = str(uuid.uuid4())
    out_filename = os.path.join(GENERATED_DIR, f"{video_id}.mp4")
    video_path = await generate_video_from_prompt(prompt, out_filename)
    save_video_metadata(video_id, prompt, "text", video_path)
    return VideoResponse(id=video_id, source=prompt, type="text", file_path=video_path)

@router.post("/generate/image", response_model=VideoResponse)
async def generate_video_from_image(file: UploadFile = File(...), prompt: str = Form("")):
    """Generate video from uploaded image and optional prompt"""
    image_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(image_path, "wb") as f:
        f.write(await file.read())
    video_id = str(uuid.uuid4())
    out_filename = os.path.join(GENERATED_DIR, f"{video_id}.mp4")
    video_path = await generate_video_from_prompt(prompt, out_filename, image_path=image_path)
    save_video_metadata(video_id, prompt, "image", video_path)
    return VideoResponse(id=video_id, source=image_path, type="image", file_path=video_path)

@router.post("/generate/video", response_model=VideoResponse)
async def generate_video_from_video(file: UploadFile = File(...), prompt: str = Form("")):
    """Generate a new video using uploaded video and optional prompt"""
    video_in_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(video_in_path, "wb") as f:
        f.write(await file.read())
    video_id = str(uuid.uuid4())
    out_filename = os.path.join(GENERATED_DIR, f"{video_id}_variation.mp4")
    video_path = await generate_video_from_prompt(prompt, out_filename, video_path=video_in_path)
    save_video_metadata(video_id, prompt, "video", video_path)
    return VideoResponse(id=video_id, source=video_in_path, type="video", file_path=video_path)

@router.get("/video/{video_id}", response_class=FileResponse)
async def get_video(video_id: str):
    """Return generated video file by ID"""
    meta = get_video_by_id(video_id)
    if meta:
        return FileResponse(meta.file_path)
    return JSONResponse({"error": "Video not found"}, status_code=404)

@router.get("/videos", response_model=list[VideoResponse])
async def list_all_videos():
    return list_videos()
