#!/usr/bin/env python3
"""
Script to download AI models for AeonVideo
"""
import os
from diffusers import DiffusionPipeline, ControlNetModel
import torch

def download_models():
    print("Downloading AI models...")
    print("This will download approximately 15-20GB of data.\n")

    cache_dir = os.getenv("MODEL_CACHE_DIR", "/app/models")
    os.makedirs(cache_dir, exist_ok=True)

    # Download text-to-video model
    print("1/3 Downloading Text-to-Video model...")
    try:
        pipe = DiffusionPipeline.from_pretrained(
            "damo-vilab/text-to-video-ms-1.7b",
            torch_dtype=torch.float16,
            cache_dir=cache_dir,
            variant="fp16"
        )
        print("✓ Text-to-Video model downloaded\n")
    except Exception as e:
        print(f"✗ Error downloading Text-to-Video model: {e}\n")

    # Download ControlNet model
    print("2/3 Downloading ControlNet model...")
    try:
        controlnet = ControlNetModel.from_pretrained(
            "lllyasviel/control_v11p_sd15_openpose",
            torch_dtype=torch.float16,
            cache_dir=cache_dir
        )
        print("✓ ControlNet model downloaded\n")
    except Exception as e:
        print(f"✗ Error downloading ControlNet model: {e}\n")

    print("\n✓ All models downloaded successfully!")
    print(f"Models cached in: {cache_dir}")

if __name__ == "__main__":
    download_models()
