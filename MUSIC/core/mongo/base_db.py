import motor.motor_asyncio
import logging
import time
from config import Config

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self._client = motor.motor_asyncio.AsyncIOMotorClient(Config.MONGO_URI)
        self.db = self._client[Config.DB_NAME]
        self.users = self.db.users
        self.admins = self.db.admins
        self.queue = self.db.queue
        self.settings = self.db.settings
        self.start_time = time.time()
        self.connected = True

    async def is_connected(self):
        """Check if database is connected using a ping"""
        try:
            await self.db.command('ping')
            return True
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            return False

    def get_collection(self, name: str):
        return self.db[name]

    async def create_index(self, collection_name: str, key: str, unique: bool = False):
        """Create an index on a collection"""
        collection = self.get_collection(collection_name)
        await collection.create_index(key, unique=unique)

db = Database()
