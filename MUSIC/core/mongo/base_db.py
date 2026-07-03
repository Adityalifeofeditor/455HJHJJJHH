import json
import motor.motor_asyncio
import asyncio
import logging
import time
from config import MONGO_URI, DB_NAME
from typing import Dict, Any, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)

class Database:
    """Centralized MongoDB Connection Handler with Pooling"""
    def __init__(self):
        self._client: Optional[motor.motor_asyncio.AsyncIOMotorClient] = None
        self._db = None
        self._connected = False
        self._last_ping = 0

    async def connect(self):
        """Establish async connection to MongoDB"""
        if not self._connected:
            try:
                # Motor handles connection pooling automatically
                self._client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
                self._db = self._client[DB_NAME]
                # Fast ping to verify connection
                await self._db.command("ping")
                self._connected = True
                self._last_ping = time.time()
                logger.info("⚡ Database connected successfully")
            except Exception as e:
                logger.error(f"❌ Database connection failed: {e}")
                self._connected = False

    async def is_connected(self) -> bool:
        """Verify connection health with smart caching"""
        if not self._connected:
            await self.connect()

        # Only ping every 30s to avoid overhead
        if time.time() - self._last_ping > 30:
            try:
                await self._db.command("ping")
                self._last_ping = time.time()
                return True
            except Exception:
                self._connected = False
                await self.connect()

        return self._connected

    def get_collection(self, name: str):
        """Retrieve collection from the centralized database"""
        if self._db is None:
            # Fallback for sync initialization if needed, Motor is lazy anyway
            self._client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
            self._db = self._client[DB_NAME]
        return self._db[name]

# Singleton instance
db = Database()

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
            
            cmd = [
                'ffprobe',
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                file_path
            ]
            
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await proc.communicate()
            
            if proc.returncode != 0:
                logger.error(f"FFprobe error: {stderr.decode()}")
                return None
            
            data = json.loads(stdout.decode())
            
            # Find audio stream
            audio_stream = None
            for stream in data.get('streams', []):
                if stream.get('codec_type') == 'audio':
                    audio_stream = stream
                    break
            
            if not audio_stream:
                return None
            
            format_info = data.get('format', {})
            duration = float(format_info.get('duration', 0))
            bitrate = int(format_info.get('bit_rate', 0)) // 1000  # Convert to kbps
            
            file_format = format_info.get('format_name', '').split(',')[0]
            channels = int(audio_stream.get('channels', 2))
            sample_rate = int(audio_stream.get('sample_rate', 44100))
            
            metadata = {
                'title': format_info.get('tags', {}).get('title'),
                'artist': format_info.get('tags', {}).get('artist'),
                'album': format_info.get('tags', {}).get('album'),
                'genre': format_info.get('tags', {}).get('genre'),
                'year': format_info.get('tags', {}).get('date'),
                'encoder': format_info.get('tags', {}).get('encoder'),
            }
            
            metadata = {k: v for k, v in metadata.items() if v}
            is_lossless = file_format in ['flac', 'wav', 'alac']
            
            return AudioFeatures(
                duration=duration,
                bitrate=bitrate,
                format=file_format,
                channels=channels,
                sample_rate=sample_rate,
                metadata=metadata,
                size=size,
                is_lossless=is_lossless
            )
            
        except Exception as e:
            logger.error(f"Error extracting audio features: {e}")
            return None
    
    @staticmethod
    def get_audio_summary(features: AudioFeatures) -> str:
        """Generate human-readable audio summary"""
        summary = [
            "🎵 **Audio Information**",
            f"📏 Duration: `{features.duration:.2f}s`",
            f"📊 Bitrate: `{features.bitrate} kbps`",
            f"📁 Format: `{features.format.upper()}`",
            f"🎚 Channels: `{features.channels}`",
            f"📈 Sample Rate: `{features.sample_rate} Hz`",
            f"💾 Size: `{features.size / 1024 / 1024:.2f} MB`",
            f"🎚 Quality: `{'Lossless' if features.is_lossless else 'Lossy'}`"
        ]
        
        if features.metadata:
            summary.append("\n📋 **Metadata:**")
            for key, value in features.metadata.items():
                summary.append(f"• {key.title()}: `{value}`")
        
        return "\n".join(summary)

    @staticmethod
    def get_compression_recommendation(features: AudioFeatures) -> Dict[str, Any]:
        """Recommend compression settings based on audio features"""
        recommendations = {
            'recommended_bitrate': '128k',
            'quality_score': 0,
            'suggested_actions': []
        }
        
        score = 0
        if features.bitrate >= 320: score += 40
        elif features.bitrate >= 256: score += 30
        elif features.bitrate >= 192: score += 20
        elif features.bitrate >= 128: score += 10
        
        if features.is_lossless:
            score += 30
            recommendations['suggested_actions'].append('Convert from lossless format')
        
        if features.duration > 300:
            recommendations['suggested_actions'].append('Long audio - consider splitting')
        
        if features.channels > 2:
            score += 10
            recommendations['suggested_actions'].append('Multi-channel audio detected')
        
        recommendations['quality_score'] = min(100, score)
        
        if features.bitrate >= 256: recommendations['recommended_bitrate'] = '192k'
        elif features.bitrate >= 192: recommendations['recommended_bitrate'] = '128k'
        else: recommendations['recommended_bitrate'] = '64k'
        
        return recommendations
