"""
Database Models using SQLAlchemy
"""
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    videos = relationship("Video", back_populates="user")
    generation_jobs = relationship("GenerationJob", back_populates="user")

class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    video_path = Column(String(500), nullable=False)
    thumbnail_path = Column(String(500))
    duration = Column(Integer)  # in seconds
    resolution = Column(String(20))
    frame_rate = Column(Integer)
    file_size = Column(Integer)  # in bytes
    status = Column(String(20), default="processing")  # processing, completed, failed
    metadata = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="videos")
    generation_job = relationship("GenerationJob", back_populates="video", uselist=False)

class GenerationJob(Base):
    __tablename__ = "generation_jobs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=True)
    job_type = Column(String(50), nullable=False)  # text2video, image2video, video2video
    prompt = Column(Text, nullable=False)
    negative_prompt = Column(Text)
    input_image_path = Column(String(500))
    input_video_path = Column(String(500))

    # Generation parameters
    num_frames = Column(Integer, default=24)
    guidance_scale = Column(Integer, default=7)
    num_inference_steps = Column(Integer, default=50)
    seed = Column(Integer)

    # Character consistency settings
    character_id = Column(String(100))
    use_controlnet = Column(Boolean, default=False)
    use_lora = Column(Boolean, default=False)
    lora_model_path = Column(String(500))

    # Job status
    celery_task_id = Column(String(255))
    status = Column(String(20), default="pending")  # pending, processing, completed, failed
    progress = Column(Integer, default=0)
    error_message = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)

    # Relationships
    user = relationship("User", back_populates="generation_jobs")
    video = relationship("Video", back_populates="generation_job")

class CharacterProfile(Base):
    __tablename__ = "character_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    character_id = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    reference_images = Column(JSON)  # List of image paths
    lora_model_path = Column(String(500))
    dreambooth_model_path = Column(String(500))
    embedding_vector = Column(JSON)  # Stored as JSON array
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
