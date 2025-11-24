"""
AI Video Generation Application - Main FastAPI Entry Point
"""
from fastapi import FastAPI, HTTPException, UploadFile, File, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import uvicorn
from typing import List, Optional
import logging

from app.config import settings
from app.database import engine, Base
from app.routers import video, generation, user, auth
from app.services.vector_db import VectorDBService
from app.services.model_loader import AIModelLoader

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting AI Video Generation Application...")

    # Create database tables
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created")

    # Initialize AI models
    model_loader = AIModelLoader()
    app.state.models = await model_loader.load_models()
    logger.info("AI models loaded successfully")

    # Initialize vector database
    vector_db = VectorDBService()
    await vector_db.initialize()
    app.state.vector_db = vector_db
    logger.info("Vector database initialized")

    yield

    # Shutdown
    logger.info("Shutting down application...")
    await vector_db.close()

# Create FastAPI application
app = FastAPI(
    title="AeonVideo - AI Video Generation API",
    description="Professional AI-powered video generation platform with character consistency",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(user.router, prefix="/api/users", tags=["Users"])
app.include_router(video.router, prefix="/api/videos", tags=["Videos"])
app.include_router(generation.router, prefix="/api/generate", tags=["Generation"])

@app.get("/")
async def root():
    return {
        "message": "AeonVideo API - AI Video Generation Platform",
        "version": "1.0.0",
        "status": "operational"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": "connected",
        "models": "loaded"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )
