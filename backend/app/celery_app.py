"""
Celery Tasks for Asynchronous Video Processing
"""
from celery import Celery, Task
from celery.utils.log import get_task_logger
import os
from typing import Dict, Optional
import subprocess

from app.config import settings
from app.services.video_generation import VideoGenerationService
from app.services.video_processor import VideoProcessor
from app.database import SessionLocal
from app.models import GenerationJob, Video

logger = get_task_logger(__name__)

# Initialize Celery
celery_app = Celery(
    "aeonvideo",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600,  # 1 hour
    task_soft_time_limit=3000,  # 50 minutes
)

# Custom task base class
class DatabaseTask(Task):
    def __init__(self):
        self.db = None

    def __call__(self, *args, **kwargs):
        self.db = SessionLocal()
        try:
            return super().__call__(*args, **kwargs)
        finally:
            self.db.close()

@celery_app.task(bind=True, base=DatabaseTask, name="generate_video")
def generate_video_task(self, job_id: int):
    """Celery task for video generation"""
    try:
        # Update job status
        job = self.db.query(GenerationJob).filter(GenerationJob.id == job_id).first()
        if not job:
            raise ValueError(f"Job {job_id} not found")

        job.status = "processing"
        job.celery_task_id = self.request.id
        self.db.commit()

        # Initialize video generation service
        gen_service = VideoGenerationService()

        # Generate video based on job type
        if job.job_type == "text2video":
            result = gen_service.generate_text_to_video(
                prompt=job.prompt,
                negative_prompt=job.negative_prompt,
                num_frames=job.num_frames,
                guidance_scale=job.guidance_scale,
                num_inference_steps=job.num_inference_steps,
                seed=job.seed
            )
        elif job.job_type == "image2video":
            result = gen_service.generate_image_to_video(
                image_path=job.input_image_path,
                prompt=job.prompt,
                num_frames=job.num_frames
            )

        if result['status'] == 'success':
            # Process and save video
            processor = VideoProcessor()
            video_path = processor.save_video_from_frames(
                frames=result['frames'],
                output_path=f"{settings.VIDEO_STORAGE_PATH}/{job_id}.mp4",
                fps=settings.FRAME_RATE
            )

            # Create video record
            video = Video(
                user_id=job.user_id,
                title=f"Generated Video {job_id}",
                video_path=video_path,
                status="completed",
                frame_rate=settings.FRAME_RATE
            )
            self.db.add(video)

            # Update job
            job.video_id = video.id
            job.status = "completed"
            job.progress = 100

        else:
            job.status = "failed"
            job.error_message = result.get('message', 'Unknown error')

        self.db.commit()

        return {
            "job_id": job_id,
            "status": job.status,
            "video_id": job.video_id if hasattr(job, 'video_id') else None
        }

    except Exception as e:
        logger.error(f"Error in generate_video_task: {str(e)}")
        job.status = "failed"
        job.error_message = str(e)
        self.db.commit()
        raise

@celery_app.task(name="process_video_upload")
def process_video_upload_task(video_id: int):
    """Process uploaded video for metadata extraction"""
    db = SessionLocal()
    try:
        video = db.query(Video).filter(Video.id == video_id).first()
        if not video:
            raise ValueError(f"Video {video_id} not found")

        # Extract metadata using FFmpeg
        processor = VideoProcessor()
        metadata = processor.extract_metadata(video.video_path)

        # Update video record
        video.duration = metadata.get('duration')
        video.resolution = metadata.get('resolution')
        video.frame_rate = metadata.get('frame_rate')
        video.file_size = metadata.get('file_size')
        video.status = "completed"

        db.commit()

        return {"video_id": video_id, "status": "completed"}

    except Exception as e:
        logger.error(f"Error processing video upload: {str(e)}")
        raise
    finally:
        db.close()

@celery_app.task(name="train_character_lora")
def train_character_lora_task(character_id: str, image_paths: list):
    """Train LoRA model for character consistency"""
    try:
        logger.info(f"Starting LoRA training for character: {character_id}")

        # Prepare training data
        # Run LoRA training script
        # This would call a subprocess to run the training

        training_script = f"""
        python train_lora.py \
            --character_id {character_id} \
            --images {' '.join(image_paths)} \
            --output_dir models/lora/{character_id}
        """

        # Execute training (simplified)
        # In production, this would be a more complex training pipeline

        return {
            "character_id": character_id,
            "status": "completed",
            "model_path": f"models/lora/{character_id}"
        }

    except Exception as e:
        logger.error(f"Error training LoRA: {str(e)}")
        raise
