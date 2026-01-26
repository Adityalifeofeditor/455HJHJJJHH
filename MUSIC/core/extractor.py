import json
import asyncio
import logging
import os
from typing import Dict, Any, Optional

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Functional Implementation ---

async def extract_audio_features(file_path: str) -> Optional[Dict[str, Any]]:
    """
    Extracts audio features from a file using ffprobe.

    Args:
        file_path: The path to the audio file.

    Returns:
        A dictionary containing audio features, or None if an error occurs.
    """
    try:
        if not os.path.exists(file_path):
            logger.error(f"File not found: {file_path}")
            return None

        size = os.path.getsize(file_path)

        cmd = [
            'ffprobe', '-v', 'quiet', '-print_format', 'json',
            '-show_format', '-show_streams', file_path
        ]

        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )

        stdout, stderr = await proc.communicate()

        if proc.returncode != 0:
            logger.error(f"FFprobe error for {file_path}: {stderr.decode()}")
            return None

        data = json.loads(stdout.decode())

        audio_stream = next((s for s in data.get('streams', []) if s.get('codec_type') == 'audio'), None)

        if not audio_stream:
            logger.warning(f"No audio stream found in {file_path}")
            return None

        format_info = data.get('format', {})
        duration = float(format_info.get('duration', 0))
        bitrate = int(format_info.get('bit_rate', 0)) // 1000
        file_format = format_info.get('format_name', '').split(',')[0]
        channels = int(audio_stream.get('channels', 2))
        sample_rate = int(audio_stream.get('sample_rate', 44100))

        tags = format_info.get('tags', {})
        metadata = {
            'title': tags.get('title'),
            'artist': tags.get('artist'),
            'album': tags.get('album'),
            'genre': tags.get('genre'),
            'year': tags.get('date'),
            'encoder': tags.get('encoder'),
        }
        metadata = {k: v for k, v in metadata.items() if v}

        is_lossless = file_format in ['flac', 'wav', 'alac']

        return {
            'duration': duration,
            'bitrate': bitrate,
            'format': file_format,
            'channels': channels,
            'sample_rate': sample_rate,
            'metadata': metadata,
            'size': size,
            'is_lossless': is_lossless
        }

    except FileNotFoundError:
        logger.error(f"ffprobe not found. Please ensure it is installed and in your PATH.")
        return None
    except Exception as e:
        logger.error(f"Error extracting audio features from {file_path}: {e}")
        return None

def get_audio_summary(features: Dict[str, Any]) -> str:
    """
    Generates a human-readable summary of audio features.

    Args:
        features: A dictionary of audio features.

    Returns:
        A formatted string summarizing the audio features.
    """
    if not features:
        return "🚫 **Audio Information Not Available**"

    summary = [
        "🎵 **Audio Information**",
        f"📏 **Duration:** `{features['duration']:.2f}s`",
        f"📊 **Bitrate:** `{features['bitrate']} kbps`",
        f"📁 **Format:** `{features['format'].upper()}`",
        f"🎚 **Channels:** `{features['channels']}`",
        f"📈 **Sample Rate:** `{features['sample_rate']} Hz`",
        f"💾 **Size:** `{features['size'] / (1024 * 1024):.2f} MB`",
        f"✨ **Quality:** `{'Lossless' if features['is_lossless'] else 'Lossy'}`"
    ]

    if features.get('metadata'):
        summary.append("\n📋 **Metadata:**")
        for key, value in features['metadata'].items():
            summary.append(f"  - **{key.title()}:** `{value}`")

    return "\n".join(summary)

def get_compression_recommendation(features: Dict[str, Any]) -> Dict[str, Any]:
    """
    Recommends compression settings based on audio features.

    Args:
        features: A dictionary of audio features.

    Returns:
        A dictionary with compression recommendations.
    """
    if not features:
        return {}

    recommendations = {
        'recommended_bitrate': '128k',
        'quality_score': 0,
        'suggested_actions': []
    }

    score = 0
    if features['bitrate'] >= 320:
        score += 40
    elif features['bitrate'] >= 256:
        score += 30
    elif features['bitrate'] >= 192:
        score += 20
    elif features['bitrate'] >= 128:
        score += 10

    if features['is_lossless']:
        score += 30
        recommendations['suggested_actions'].append('Consider converting from lossless for smaller size.')

    if features['duration'] > 600:  # > 10 minutes
        recommendations['suggested_actions'].append('Audio is long; consider splitting if needed.')

    if features['channels'] > 2:
        score += 10
        recommendations['suggested_actions'].append('Multi-channel audio can be down-mixed to stereo.')

    recommendations['quality_score'] = min(100, score)

    if features['bitrate'] >= 256:
        recommendations['recommended_bitrate'] = '192k'
    elif features['bitrate'] >= 192:
        recommendations['recommended_bitrate'] = '128k'
    else:
        recommendations['recommended_bitrate'] = '96k'

    return recommendations
