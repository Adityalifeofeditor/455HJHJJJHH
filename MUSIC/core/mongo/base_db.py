import motor.motor_asyncio
import config
import time
import logging

logger = logging.getLogger(__name__)

class Database:
    """Centralized MongoDB connection handler"""
    
    def __init__(self):
        self._client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
        self.db = self._client[config.DB_NAME]
        self.connected = False
        self.start_time = time.time()

    async def is_connected(self) -> bool:
        """Check if database is connected"""
        try:
            await self._client.admin.command('ping')
            self.connected = True
            return True
        except Exception as e:
            logger.error(f"MongoDB connection error: {e}")
            self.connected = False
            return False

    def get_collection(self, name: str):
        """Get a collection by name"""
        return self.db[name]
    
    async def create_indexes(self):
        """Bolt Optimization: Create indexes for frequently queried fields"""
        try:
            users = self.get_collection("users")
            await users.create_index("user_id", unique=True)
            await users.create_index("is_premium")
            await users.create_index("is_banned")
            logger.info("Database indexes created successfully")
        except Exception as e:
            logger.error(f"Error creating indexes: {e}")

# Singleton instance
db = Database()
