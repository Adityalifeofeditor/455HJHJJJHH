import motor.motor_asyncio
import config
import time
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self._client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
        self.db = self._client[config.DB_NAME]
        self.start_time = time.time()

    def get_collection(self, name: str):
        return self.db[name]

    async def is_connected(self) -> bool:
        try:
            await self.db.command('ping')
            return True
        except Exception:
            return False

    @property
    def connected(self) -> bool:
        # Since we are using an async driver, a sync property for status
        # is usually just a guess or last known state.
        # For compatibility with legacy code:
        return True

db = Database()
