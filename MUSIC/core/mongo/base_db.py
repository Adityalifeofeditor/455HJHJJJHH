import logging
import time
from motor.motor_asyncio import AsyncIOMotorClient
import config

# Re-exporting for backward compatibility
from MUSIC.core.extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

class MongoDatabase:
    """Centralized MongoDB connection handler"""
    
    def __init__(self):
        self._client = None
        self._db = None
        self.connected = False
        self.start_time = time.time()

    async def connect(self):
        """Establish connection to MongoDB"""
        if not self.connected:
            try:
                self._client = AsyncIOMotorClient(config.MONGO_URI)
                self._db = self._client[config.DB_NAME]
                # Test connection
                await self._db.command("ping")
                self.connected = True
                logger.info("Successfully connected to MongoDB")
            except Exception as e:
                logger.error(f"Failed to connect to MongoDB: {e}")
                self.connected = False
        return self.connected

    async def is_connected(self) -> bool:
        """Check if database is connected"""
        if not self.connected:
            return await self.connect()
        return True

    def get_collection(self, name: str):
        """Get a MongoDB collection"""
        if self._db is None:
            # Lazy initialization for cases where connect() hasn't been awaited yet
            self._client = AsyncIOMotorClient(config.MONGO_URI)
            self._db = self._client[config.DB_NAME]
            self.connected = True
        return self._db[name]

# Global database instance
db = MongoDatabase()
