import motor.motor_asyncio
from config import MONGO_URI, DB_NAME
import logging
import time

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self._client = None
        self.db = None
        self.connected = False
        self.start_time = time.time()

    async def is_connected(self) -> bool:
        if self.connected:
            return True
        try:
            if not self._client:
                self._client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
                self.db = self._client[DB_NAME]
            # Simple ping to check connection
            await self.db.command("ping")
            self.connected = True
            return True
        except Exception as e:
            logger.error(f"MongoDB connection error: {e}")
            self.connected = False
            return False

    def get_collection(self, name: str):
        if not self.db:
            self._client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
            self.db = self._client[DB_NAME]
        return self.db[name]

db = Database()
