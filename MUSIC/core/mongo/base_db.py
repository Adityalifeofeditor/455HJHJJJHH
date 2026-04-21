import motor.motor_asyncio
from config import MONGO_URI, DB_NAME
import logging
import asyncio

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self._client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
        self.db = self._client[DB_NAME]
        self.connected = True # Motor is lazy, so we assume true until failure

    async def is_connected(self):
        try:
            # Ping the server to check connectivity
            await self._client.admin.command('ping')
            self.connected = True
            return True
        except Exception as e:
            logger.error(f"MongoDB connection error: {e}")
            self.connected = False
            return False

    def get_collection(self, name: str):
        return self.db[name]

db = Database()
