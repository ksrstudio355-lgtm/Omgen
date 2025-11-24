
# Create comprehensive folder structure and file documentation for AeonVideo AI Generator
import json

project_structure = {
    "omgen": {
        "description": "Root project directory",
        "subdirs": {
            "backend": {
                "description": "FastAPI backend application",
                "subdirs": {
                    "app": {
                        "description": "Main application package",
                        "files": {
                            "__init__.py": "Package initialization",
                            "main.py": "FastAPI application entry point",
                            "config.py": "Configuration settings (DB, Redis, paths)",
                            "dependencies.py": "Dependency injection functions"
                        },
                        "subdirs": {
                            "api": {
                                "description": "API routes and endpoints",
                                "files": {
                                    "__init__.py": "",
                                    "routes.py": "Main API router",
                                    "video_generation.py": "Video generation endpoints",
                                    "video_management.py": "Video CRUD endpoints",
                                    "character_management.py": "Character consistency endpoints"
                                }
                            },
                            "core": {
                                "description": "Core business logic",
                                "files": {
                                    "__init__.py": "",
                                    "video_processor.py": "Video generation orchestrator",
                                    "character_manager.py": "Character consistency handler",
                                    "prompt_handler.py": "Prompt processing and enhancement"
                                }
                            },
                            "models": {
                                "description": "AI model management",
                                "files": {
                                    "__init__.py": "",
                                    "diffusion_model.py": "Stable Diffusion/ControlNet wrapper",
                                    "lora_manager.py": "LoRA model loader and manager",
                                    "dreambooth_trainer.py": "DreamBooth training logic"
                                }
                            },
                            "db": {
                                "description": "Database models and operations",
                                "files": {
                                    "__init__.py": "",
                                    "models.py": "SQLAlchemy models (Video, Character, Generation)",
                                    "database.py": "Database connection and session",
                                    "crud.py": "CRUD operations"
                                }
                            },
                            "vector_store": {
                                "description": "FAISS vector database",
                                "files": {
                                    "__init__.py": "",
                                    "faiss_manager.py": "FAISS index management",
                                    "embeddings.py": "Character/scene embedding generation"
                                }
                            },
                            "tasks": {
                                "description": "Celery background tasks",
                                "files": {
                                    "__init__.py": "",
                                    "celery_app.py": "Celery application configuration",
                                    "video_tasks.py": "Video generation tasks",
                                    "processing_tasks.py": "Video processing (FFmpeg, MoviePy)"
                                }
                            },
                            "schemas": {
                                "description": "Pydantic schemas",
                                "files": {
                                    "__init__.py": "",
                                    "video.py": "Video request/response schemas",
                                    "character.py": "Character schemas",
                                    "generation.py": "Generation job schemas"
                                }
                            },
                            "utils": {
                                "description": "Utility functions",
                                "files": {
                                    "__init__.py": "",
                                    "video_utils.py": "FFmpeg/MoviePy utilities",
                                    "image_utils.py": "Image preprocessing",
                                    "file_manager.py": "File upload/storage"
                                }
                            }
                        }
                    },
                    "tests": {
                        "description": "Backend tests",
                        "files": {
                            "__init__.py": "",
                            "test_api.py": "API endpoint tests",
                            "test_video_generation.py": "Video generation tests"
                        }
                    }
                },
                "files": {
                    "requirements.txt": "Python dependencies",
                    "celery_worker.py": "Celery worker startup script",
                    "run.py": "FastAPI server startup",
                    ".env.example": "Environment variables template"
                }
            },
            "frontend": {
                "description": "React frontend application",
                "subdirs": {
                    "public": {
                        "description": "Public static files",
                        "files": {
                            "index.html": "HTML template",
                            "favicon.ico": "Favicon"
                        }
                    },
                    "src": {
                        "description": "React source code",
                        "subdirs": {
                            "components": {
                                "description": "React components",
                                "files": {
                                    "VideoPlayer.jsx": "Video player component",
                                    "VideoUpload.jsx": "File upload component",
                                    "PromptInput.jsx": "Prompt input form",
                                    "GenerationHistory.jsx": "Generation history list",
                                    "CharacterManager.jsx": "Character management UI"
                                }
                            },
                            "pages": {
                                "description": "Page components",
                                "files": {
                                    "Home.jsx": "Home/dashboard page",
                                    "Generate.jsx": "Video generation page",
                                    "Library.jsx": "Video library page"
                                }
                            },
                            "services": {
                                "description": "API services",
                                "files": {
                                    "api.js": "Axios API client",
                                    "videoService.js": "Video API calls",
                                    "characterService.js": "Character API calls"
                                }
                            },
                            "hooks": {
                                "description": "Custom React hooks",
                                "files": {
                                    "useVideoGeneration.js": "Video generation hook",
                                    "useWebSocket.js": "WebSocket connection hook"
                                }
                            },
                            "utils": {
                                "description": "Utility functions",
                                "files": {
                                    "constants.js": "Constants",
                                    "helpers.js": "Helper functions"
                                }
                            }
                        },
                        "files": {
                            "App.jsx": "Main App component",
                            "index.js": "React entry point",
                            "App.css": "Global styles"
                        }
                    }
                },
                "files": {
                    "package.json": "NPM dependencies",
                    ".env.example": "Environment variables",
                    "README.md": "Frontend documentation"
                }
            },
            "scripts": {
                "description": "Setup and utility scripts",
                "files": {
                    "install_system_deps.sh": "System dependencies installation (Ubuntu)",
                    "setup_python_env.sh": "Python environment setup",
                    "setup_models.sh": "Download AI models",
                    "start_all.sh": "Start all services",
                    "stop_all.sh": "Stop all services"
                }
            },
            "models": {
                "description": "AI model files directory",
                "subdirs": {
                    "stable_diffusion": {
                        "description": "Stable Diffusion models"
                    },
                    "controlnet": {
                        "description": "ControlNet models"
                    },
                    "lora": {
                        "description": "LoRA models for character consistency"
                    },
                    "dreambooth": {
                        "description": "DreamBooth trained models"
                    }
                }
            },
            "data": {
                "description": "Data storage",
                "subdirs": {
                    "uploads": {
                        "description": "User uploaded files"
                    },
                    "generated": {
                        "description": "Generated videos"
                    },
                    "faiss_index": {
                        "description": "FAISS vector index files"
                    }
                }
            },
            "docker": {
                "description": "Docker configuration (optional)",
                "files": {
                    "Dockerfile.backend": "Backend Dockerfile",
                    "Dockerfile.frontend": "Frontend Dockerfile",
                    "docker-compose.yml": "Docker compose (if user wants it later)"
                }
            }
        },
        "files": {
            "README.md": "Main project documentation",
            ".gitignore": "Git ignore file",
            "setup.sh": "Master setup script"
        }
    }
}

# Function to print directory structure
def print_structure(d, indent=0, prefix=""):
    if isinstance(d, dict):
        for key, value in d.items():
            if key in ["subdirs", "files"]:
                continue
            if key == "description":
                print(f"{prefix}# {value}")
                continue
            
            is_dir = isinstance(value, dict) and "subdirs" in value
            symbol = "📁" if is_dir else "📄"
            print(f"{prefix}{symbol} {key}")
            
            if isinstance(value, dict):
                desc = value.get("description", "")
                if desc and key not in ["subdirs", "files"]:
                    print(f"{prefix}   └─ {desc}")
                
                if "files" in value:
                    for fname, fdesc in value["files"].items():
                        print(f"{prefix}   📄 {fname}")
                        if fdesc:
                            print(f"{prefix}      └─ {fdesc}")
                
                if "subdirs" in value:
                    for subdir_name, subdir_content in value["subdirs"].items():
                        print(f"{prefix}   📁 {subdir_name}")
                        if isinstance(subdir_content, dict) and "description" in subdir_content:
                            print(f"{prefix}      └─ {subdir_content['description']}")
                        print_structure(subdir_content, indent+6, prefix + "      ")

print("=" * 80)
print("AEONVIDEO - AI VIDEO GENERATOR PROJECT STRUCTURE")
print("=" * 80)
print()
print_structure(project_structure)

print("\n" + "=" * 80)
print("STRUCTURE COMPLETE")
print("=" * 80)
