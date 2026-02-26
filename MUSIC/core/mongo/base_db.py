import motor.motor_asyncio
import config
import logging
import time
import json
import asyncio
from typing import Dict, Any, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)

class Database:
    """Centralized MongoDB connection handler for the bot"""
    def __init__(self):
        # Initialize client with pool settings for better performance
        self._client = motor.motor_asyncio.AsyncIOMotorClient(
            config.MONGO_URI,
            maxPoolSize=100,
            minPoolSize=10,
            serverSelectionTimeoutMS=5000
        )
        self.db = self._client[config.DB_NAME]
        self.start_time = time.time()
        self.connected = False

    async def is_connected(self) -> bool:
        """Check if database is connected"""
        try:
            # Ping the server to check connectivity
            await self._client.admin.command('ping')
            self.connected = True
            return True
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            self.connected = False
            return False

    def get_collection(self, collection_name: str, db_name: str = None):
        """Get a collection by name, optionally specifying a database"""
        target_db = self._client[db_name] if db_name else self.db
        return target_db[collection_name]

# Global instance for shared connection pool
db = Database()

# --- Legacy classes from original base_db.py (also available in extractor.py) ---

@dataclass
class AudioFeatures:
    """Audio feature extraction result"""
    duration: float
    bitrate: int
    format: str
    channels: int
    sample_rate: int
    metadata: Dict[str, Any]
    size: int
    is_lossless: bool
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'duration': self.duration,
            'bitrate': self.bitrate,
            'format': self.format,
            'channels': self.channels,
            'sample_rate': self.sample_rate,
            'metadata': self.metadata,
            'size': self.size,
            'is_lossless': self.is_lossless
        }

class AudioFeatureExtractor:
    """Extract audio features using ffprobe"""
    
    @staticmethod
    async def extract(file_path: str) -> Optional[AudioFeatures]:
        """Extract audio features from file"""
        try:
            import os
            size = os.path.getsize(file_path)
            cmd = ['ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', file_path]
            proc = await asyncio.create_subprocess_exec(*cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
            stdout, stderr = await proc.communicate()
            if proc.returncode != 0:
                logger.error(f"FFprobe error: {stderr.decode()}")
                return None
            data = json.loads(stdout.decode())
            audio_stream = next((s for s in data.get('streams', []) if s.get('codec_type') == 'audio'), None)
            if not audio_stream: return None
            format_info = data.get('format', {})
            duration = float(format_info.get('duration', 0))
            bitrate = int(format_info.get('bit_rate', 0)) // 1000
            file_format = format_info.get('format_name', '').split(',')[0]
            channels = int(audio_stream.get('channels', 2))
            sample_rate = int(audio_stream.get('sample_rate', 44100))
            metadata = {k: v for k, v in {
                'title': format_info.get('tags', {}).get('title'),
                'artist': format_info.get('tags', {}).get('artist'),
                'album': format_info.get('tags', {}).get('album'),
                'genre': format_info.get('tags', {}).get('genre'),
                'year': format_info.get('tags', {}).get('date'),
                'encoder': format_info.get('tags', {}).get('encoder'),
            }.items() if v}
            is_lossless = file_format in ['flac', 'wav', 'alac']
            return AudioFeatures(duration=duration, bitrate=bitrate, format=file_format, channels=channels,
                                 sample_rate=sample_rate, metadata=metadata, size=size, is_lossless=is_lossless)
        except Exception as e:
            logger.error(f"Error extracting audio features: {e}")
            return None
    
    @staticmethod
    def get_audio_summary(features: AudioFeatures) -> str:
        """Generate human-readable audio summary"""
        summary = [f"🎵 **Audio Information**", f"📏 Duration: `{features.duration:.2f}s`", f"📊 Bitrate: `{features.bitrate} kbps`",
                   f"📁 Format: `{features.format.upper()}`", f"🎚 Channels: `{features.channels}`",
                   f"📈 Sample Rate: `{features.sample_rate} Hz`", f"💾 Size: `{features.size / 1024 / 1024:.2f} MB`",
                   f"🎚 Quality: `{'Lossless' if features.is_lossless else 'Lossy'}`"]
        if features.metadata:
            summary.append("\n📋 **Metadata:**")
            for key, value in features.metadata.items(): summary.append(f"• {key.title()}: `{value}`")
        return "\n".join(summary)
    
    @staticmethod
    def get_compression_recommendation(features: AudioFeatures) -> Dict[str, Any]:
        """Recommend compression settings"""
        recommendations = {'recommended_bitrate': '128k', 'quality_score': 0, 'suggested_actions': []}
        score = 0
        if features.bitrate >= 320: score += 40
        elif features.bitrate >= 256: score += 30
        elif features.bitrate >= 192: score += 20
        elif features.bitrate >= 128: score += 10
        if features.is_lossless:
            score += 30
            recommendations['suggested_actions'].append('Convert from lossless format')
        if features.duration > 300: recommendations['suggested_actions'].append('Long audio - consider splitting')
        if features.channels > 2:
            score += 10
            recommendations['suggested_actions'].append('Multi-channel audio detected')
        recommendations['quality_score'] = min(100, score)
        if features.bitrate >= 256: recommendations['recommended_bitrate'] = '192k'
        elif features.bitrate >= 192: recommendations['recommended_bitrate'] = '128k'
        else: recommendations['recommended_bitrate'] = '64k'
        return recommendations
