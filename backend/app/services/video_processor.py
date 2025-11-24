"""
Video Processing Utilities using FFmpeg and OpenCV
"""
import cv2
import numpy as np
from moviepy.editor import ImageSequenceClip
import subprocess
import json
from pathlib import Path
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class VideoProcessor:
    def __init__(self):
        self.ffmpeg_path = "ffmpeg"
        self.ffprobe_path = "ffprobe"

    def save_video_from_frames(
        self,
        frames: List[np.ndarray],
        output_path: str,
        fps: int = 24
    ) -> str:
        """Save video frames to file using MoviePy"""
        try:
            # Ensure output directory exists
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)

            # Convert frames to proper format
            frames_rgb = [self._ensure_rgb(frame) for frame in frames[0]]

            # Create video clip
            clip = ImageSequenceClip(frames_rgb, fps=fps)
            clip.write_videofile(output_path, codec='libx264', audio=False)

            logger.info(f"Video saved to: {output_path}")
            return output_path

        except Exception as e:
            logger.error(f"Error saving video: {str(e)}")
            raise

    def extract_metadata(self, video_path: str) -> Dict:
        """Extract video metadata using FFprobe"""
        try:
            cmd = [
                self.ffprobe_path,
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                video_path
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)
            metadata = json.loads(result.stdout)

            # Extract relevant information
            video_stream = next(
                s for s in metadata['streams'] if s['codec_type'] == 'video'
            )

            return {
                'duration': float(metadata['format']['duration']),
                'resolution': f"{video_stream['width']}x{video_stream['height']}",
                'frame_rate': eval(video_stream['r_frame_rate']),
                'file_size': int(metadata['format']['size'])
            }

        except Exception as e:
            logger.error(f"Error extracting metadata: {str(e)}")
            return {}

    def extract_frames(self, video_path: str, num_frames: int = None) -> List[np.ndarray]:
        """Extract frames from video using OpenCV"""
        try:
            cap = cv2.VideoCapture(video_path)
            frames = []

            if num_frames:
                total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                frame_indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)

                for idx in frame_indices:
                    cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                    ret, frame = cap.read()
                    if ret:
                        frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            else:
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

            cap.release()
            return frames

        except Exception as e:
            logger.error(f"Error extracting frames: {str(e)}")
            return []

    def _ensure_rgb(self, frame: np.ndarray) -> np.ndarray:
        """Ensure frame is in RGB format"""
        if len(frame.shape) == 2:
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
        elif frame.shape[2] == 4:
            frame = cv2.cvtColor(frame, cv2.COLOR_RGBA2RGB)
        return frame
