import time
import asyncio
import logging
import json
import subprocess
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from motor.motor_asyncio import AsyncIOMotorClient
import config

logger = logging.getLogger(__name__)

# --- Compatibility Classes (Maintained from legacy base_db.py) ---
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
            # Get basic file info
            import os
            size = os.path.getsize(file_path)
            
            # Extract audio info using ffprobe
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
            
            # Extract features
            format_info = data.get('format', {})
            duration = float(format_info.get('duration', 0))
            bitrate = int(format_info.get('bit_rate', 0)) // 1000  # Convert to kbps
            
            # Determine format
            file_format = format_info.get('format_name', '').split(',')[0]
            
            # Get audio-specific features
            channels = int(audio_stream.get('channels', 2))
            sample_rate = int(audio_stream.get('sample_rate', 44100))
            
            # Extract metadata
            metadata = {
                'title': format_info.get('tags', {}).get('title'),
                'artist': format_info.get('tags', {}).get('artist'),
                'album': format_info.get('tags', {}).get('album'),
                'genre': format_info.get('tags', {}).get('genre'),
                'year': format_info.get('tags', {}).get('date'),
                'encoder': format_info.get('tags', {}).get('encoder'),
            }
            
            # Clean None values
            metadata = {k: v for k, v in metadata.items() if v}
            
            # Determine if lossless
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
        summary = []
        
        # Basic info
        summary.append(f"🎵 **Audio Information**")
        summary.append(f"📏 Duration: `{features.duration:.2f}s`")
        summary.append(f"📊 Bitrate: `{features.bitrate} kbps`")
        summary.append(f"📁 Format: `{features.format.upper()}`")
        summary.append(f"🎚 Channels: `{features.channels}`")
        summary.append(f"📈 Sample Rate: `{features.sample_rate} Hz`")
        summary.append(f"💾 Size: `{features.size / 1024 / 1024:.2f} MB`")
        summary.append(f"🎚 Quality: `{'Lossless' if features.is_lossless else 'Lossy'}`")
        
        # Metadata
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
        
        # Quality score calculation (0-100)
        score = 0
        
        # Bitrate scoring
        if features.bitrate >= 320:
            score += 40
        elif features.bitrate >= 256:
            score += 30
        elif features.bitrate >= 192:
            score += 20
        elif features.bitrate >= 128:
            score += 10
        
        # Format scoring
        if features.is_lossless:
            score += 30
            recommendations['suggested_actions'].append('Convert from lossless format')
        
        # Duration scoring
        if features.duration > 300:  # >5 minutes
            recommendations['suggested_actions'].append('Long audio - consider splitting')
        
        # Channel scoring
        if features.channels > 2:
            score += 10
            recommendations['suggested_actions'].append('Multi-channel audio detected')
        
        recommendations['quality_score'] = min(100, score)
        
        # Bitrate recommendation
        if features.bitrate >= 256:
            recommendations['recommended_bitrate'] = '192k'
        elif features.bitrate >= 192:
            recommendations['recommended_bitrate'] = '128k'
        else:
            recommendations['recommended_bitrate'] = '64k'
        
        return recommendations

# --- Core Database Handler ---

class Database:
    """Centralized MongoDB handler with connection pooling and health cache"""
    def __init__(self):
        self._client: Optional[AsyncIOMotorClient] = None
        self._db = None
        self.start_time = time.time()
        self._last_ping = 0
        self._connected = False

    async def connect(self):
        if self._client is None:
            # Initialize client with connection pooling
            # Use MONGO_URI from config
            uri = getattr(config, 'MONGO_URI', None)
            db_name = getattr(config, 'DB_NAME', 'audio_bot')

            if not uri:
                # Fallback to MONGO_DB if MONGO_URI is missing
                uri = getattr(config, 'MONGO_DB', None)

            if not uri:
                logger.error("No MongoDB URI found in config!")
                return

            self._client = AsyncIOMotorClient(
                uri,
                maxPoolSize=100,
                minPoolSize=10,
                serverSelectionTimeoutMS=5000
            )
            self._db = self._client[db_name]
            logger.info(f"MongoDB connection pool initialized (DB: {db_name}).")

    async def is_connected(self) -> bool:
        """Check connection health with 30s cache"""
        now = time.time()
        if now - self._last_ping < 30 and self._client:
            return self._connected

        try:
            await self.connect()
            if self._client:
                # Minimal ping
                await self._client.admin.command('ping')
                self._connected = True
                self._last_ping = now
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            self._connected = False
        return self._connected

    @property
    def connected(self) -> bool:
        """Immediate status check (non-blocking)"""
        return self._connected

    def get_collection(self, name: str, db_name: Optional[str] = None):
        """Get collection from specific database or default"""
        if db_name and self._client:
            return self._client[db_name][name]
        if self._db is not None:
            return self._db[name]

        # If client exists but _db is None (should not happen if connect() was called)
        if self._client:
            default_db_name = getattr(config, 'DB_NAME', 'audio_bot')
            return self._client[default_db_name][name]

        return None

# Global database instance
db = Database()
