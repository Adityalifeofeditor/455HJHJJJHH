import json
import subprocess
import asyncio
import time
import logging
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from motor.motor_asyncio import AsyncIOMotorClient
import config

logger = logging.getLogger(__name__)

class Database:
    """Centralized database management with connection pooling"""

    def __init__(self):
        self._client: Optional[AsyncIOMotorClient] = None
        self._db = None
        self.start_time = time.time()
        self._connected = False
        self._last_ping = 0
        self._ping_interval = 30  # Seconds

    async def connect(self):
        """Establish connection if not already connected"""
        if not self._client:
            try:
                self._client = AsyncIOMotorClient(config.MONGO_URI)
                self._db = self._client[config.DB_NAME]
                self._connected = True
                logger.info(f"Connected to MongoDB: {config.DB_NAME}")
            except Exception as e:
                logger.error(f"Failed to connect to MongoDB: {e}")
                self._connected = False
        return self._connected

    async def is_connected(self) -> bool:
        """Check if database is connected with smart caching"""
        if not self._client:
            return await self.connect()

        # Periodic ping to ensure connection is still alive
        now = time.time()
        if now - self._last_ping > self._ping_interval:
            try:
                await self._client.admin.command('ping')
                self._connected = True
                self._last_ping = now
            except Exception as e:
                logger.error(f"MongoDB ping failed: {e}")
                self._connected = False
                self._client = None  # Force reconnection

        return self._connected

    def get_collection(self, name: str):
        """Get collection from the centralized database"""
        if self._db is None:
            raise RuntimeError("Database not connected. Call connect() first.")
        return self._db[name]

    def get_db(self, name: str):
        """Get a specific database from the client instance"""
        if self._client is None:
            raise RuntimeError("Database not connected. Call connect() first.")
        return self._client[name]

    @property
    def users(self):
        """Legacy access for compatibility with 'users' collection"""
        return self.get_collection("users")

    @property
    def users_db(self):
        """Legacy access for compatibility with 'users_db' collection"""
        return self.get_collection("users_db")

    async def create_index(self, collection_name: str, keys: List[tuple], unique: bool = False, sparse: bool = False):
        """Utility to ensure indexes exist for performance"""
        try:
            collection = self.get_collection(collection_name)
            await collection.create_index(keys, unique=unique, sparse=sparse)
            logger.info(f"Index ensured for {collection_name}: {keys}")
        except Exception as e:
            logger.error(f"Failed to create index for {collection_name}: {e}")

    async def ensure_indexes(self):
        """Automate the creation of critical performance indexes"""
        if not await self.is_connected():
            return

        # Unique index for users in 'users' collection
        await self.create_index("users", [("user_id", 1)], unique=True)
        await self.create_index("users", [("user", 1)], unique=True, sparse=True)

        # Unique index for users in 'users_db' collection
        await self.create_index("users_db", [("user", 1)], unique=True)

        # Index for admin settings
        await self.create_index("admin", [("key", 1)], unique=True)

# Global singleton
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
