import time
import logging
from types import SimpleNamespace
from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_URI, DB_NAME
from ..extractor import AudioFeatures, AudioFeatureExtractor # Re-export for compatibility

logger = logging.getLogger(__name__)

class MongoDB:
    def __init__(self):
        self._client = AsyncIOMotorClient(MONGO_URI)
        self._db = self._client[DB_NAME]
        self.connected = True
        self.start_time = time.time()

    async def is_connected(self) -> bool:
        try:
            # The ismaster command is cheap and does not require auth.
            await self._db.command('ismaster')
            self.connected = True
            return True
        except Exception as e:
            logger.error(f"MongoDB connection error: {e}")
            self.connected = False
            return False

    def get_collection(self, name: str):
        return self._db[name]

# Global database instance
db = MongoDB()
