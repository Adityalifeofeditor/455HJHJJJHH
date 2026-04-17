import motor.motor_asyncio
import config
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self._client = None
        self._db = None
        self._connected = False

    async def _initialize(self):
        if not self._client:
            try:
                self._client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
                self._db = self._client[config.DB_NAME]
                self._connected = True
            except Exception as e:
                logger.error(f"Failed to connect to MongoDB: {e}")
                self._connected = False

    async def is_connected(self) -> bool:
        if not self._client:
            await self._initialize()
        return self._connected

    def get_collection(self, name: str):
        if not self._db:
            # Fallback to synchronous client creation for immediate access if needed,
            # though async initialize is preferred.
            self._client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
            self._db = self._client[config.DB_NAME]
        return self._db[name]

db = Database()
