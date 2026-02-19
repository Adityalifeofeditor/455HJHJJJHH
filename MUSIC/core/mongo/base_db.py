import asyncio
import logging
from motor.motor_asyncio import AsyncIOMotorClient
from types import SimpleNamespace
import config

# Relative import for backward compatibility
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Centralized MongoDB connection
client = AsyncIOMotorClient(config.MONGO_URI)
database = client[config.DB_NAME]

# Centralized database object
db = SimpleNamespace()
db.client = client
db.database = database
db.connected = True  # Initial state

def get_collection(name):
    """Get a MongoDB collection"""
    return database[name]

async def is_connected():
    """Check if MongoDB is connected"""
    try:
        # Ping the server to check connectivity
        await client.admin.command('ping')
        db.connected = True
        return True
    except Exception as e:
        logger.error(f"MongoDB connection check failed: {e}")
        db.connected = False
        return False

# Attach methods to db object
db.get_collection = get_collection
db.is_connected = is_connected

# Start time for uptime calculation
import time
db.start_time = time.time()
