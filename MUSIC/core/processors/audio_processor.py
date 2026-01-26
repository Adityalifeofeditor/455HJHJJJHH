import asyncio
import os
import json
import logging
from typing import Optional, Tuple
from MUSIC.core.extractor import AudioFeatureExtractor

logger = logging.getLogger(__name__)

async def compress_audio(
    input_file: str, 
    output_file: str, 
    bitrate: str = "128k"
) -> bool:
    """Compress audio file"""
    if not os.path.exists(input_file):
        logger.error(f"Input file not found: {input_file}")
        return False
    
    cmd = [
        "ffmpeg", "-y",
        "-i", input_file,
        "-map_metadata", "-1",
        "-vn",
        "-ac", "2",
        "-b:a", bitrate,
        "-f", "mp3",
        output_file
    ]
    
    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
        _, err = await proc.communicate()
        
        if proc.returncode != 0:
            logger.error(f"FFmpeg error: {err.decode(errors='ignore')}")
            return False
        
        if not os.path.exists(output_file) or os.path.getsize(output_file) == 0:
            logger.error("Compressed file is empty")
            return False
        
        return True
        
    except Exception as e:
        logger.error(f"Compression error: {e}")
        return False

async def get_audio_duration(file_path: str) -> float:
    """Get audio duration in seconds"""
    if not os.path.exists(file_path):
        return 0.0
    
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json",
        file_path
    ]
    
    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
        out, _ = await proc.communicate()
        data = json.loads(out)
        return float(data["format"]["duration"])
        
    except Exception:
        return 0.0

async def process_audio(
    input_path: str,
    output_path: str,
    settings: Dict,
    extract_features: bool = True
) -> Tuple[bool, Optional[Dict]]:
    """Process audio file with compression and feature extraction"""
    features = None
    
    # Extract features if enabled
    if extract_features and config.ENABLE_AUDIO_FEATURES:
        features = await AudioFeatureExtractor.extract(input_path)
    
    # Apply compression if enabled
    if settings.get("compression", True):
        bitrate = settings.get("bitrate", "128k")
        success = await AudioProcessor.compress_audio(
            input_path, output_path, bitrate
        )
        if not success:
            return False, features
    else:
        # Just copy the file
        import shutil
        shutil.copy2(input_path, output_path)
    
    return True, features
