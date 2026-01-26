import asyncio
import os
import json
import logging
import shutil
from typing import Optional, Tuple, Dict, Any

from config import ENABLE_AUDIO_FEATURES
from MUSIC.core.extractor import extract_audio_features

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Audio Processing Functions ---

async def compress_audio(input_file: str, output_file: str, bitrate: str = "128k") -> bool:
    """
    Compresses an audio file to MP3 format using FFmpeg.

    Args:
        input_file: The path to the source audio file.
        output_file: The path to save the compressed MP3 file.
        bitrate: The target bitrate for the compression (e.g., "128k").

    Returns:
        True if compression is successful, False otherwise.
    """
    if not os.path.exists(input_file):
        logger.error(f"Input file not found for compression: {input_file}")
        return False

    cmd = [
        "ffmpeg", "-y", "-i", input_file,
        "-map_metadata", "-1", "-vn", "-ac", "2",
        "-b:a", bitrate, "-f", "mp3", output_file
    ]

    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        _, stderr = await proc.communicate()

        if proc.returncode != 0:
            logger.error(f"FFmpeg compression error: {stderr.decode(errors='ignore')}")
            return False

        if not os.path.exists(output_file) or os.path.getsize(output_file) == 0:
            logger.error("FFmpeg produced an empty output file after compression.")
            return False

        logger.info(f"Successfully compressed {input_file} to {output_file}")
        return True

    except FileNotFoundError:
        logger.error("FFmpeg is not installed or not found in PATH.")
        return False
    except Exception as e:
        logger.error(f"An unexpected error occurred during compression: {e}")
        return False

async def get_audio_duration(file_path: str) -> float:
    """
    Retrieves the duration of an audio file in seconds using ffprobe.

    Args:
        file_path: The path to the audio file.

    Returns:
        The duration in seconds, or 0.0 if an error occurs.
    """
    if not os.path.exists(file_path):
        logger.warning(f"File not found for duration check: {file_path}")
        return 0.0

    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "json", file_path
    ]

    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, _ = await proc.communicate()
        data = json.loads(stdout)
        return float(data["format"]["duration"])

    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        logger.error(f"Could not get duration for {file_path}. ffprobe might be missing or file is corrupt.")
        return 0.0
    except Exception as e:
        logger.error(f"An unexpected error occurred while getting duration: {e}")
        return 0.0

async def process_audio(
    input_path: str,
    output_path: str,
    settings: Dict[str, Any]
) -> Tuple[bool, Optional[Dict[str, Any]]]:
    """
    Processes an audio file, including feature extraction and compression.

    Args:
        input_path: Path to the source audio file.
        output_path: Path to save the processed file.
        settings: A dictionary of user settings for processing.

    Returns:
        A tuple containing a success boolean and an optional dictionary of audio features.
    """
    features = None
    
    if ENABLE_AUDIO_FEATURES:
        features = await extract_audio_features(input_path)
    
    if settings.get("compression", True):
        bitrate = settings.get("bitrate", "128k")
        success = await compress_audio(input_path, output_path, bitrate)
        if not success:
            return False, features
    else:
        try:
            shutil.copy2(input_path, output_path)
        except Exception as e:
            logger.error(f"Failed to copy file from {input_path} to {output_path}: {e}")
            return False, features

    return True, features
