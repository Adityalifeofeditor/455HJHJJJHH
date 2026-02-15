import motor.motor_asyncio
from config import MONGO_URI, DB_NAME
from types import SimpleNamespace
import time
import logging
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Initialize Motor Client
_client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
_db = _client[DB_NAME]
_start_time = time.time()

async def is_connected() -> bool:
    """Check if database is connected"""
    try:
        await _client.admin.command('ping')
        db.connected = True
        return True
    except Exception as e:
        logger.error(f"MongoDB connection error: {e}")
        db.connected = False
        return False

def get_collection(name: str):
    """Get MongoDB collection"""
    return _db[name]

# Centralized database object for backward compatibility
db = SimpleNamespace(
    get_collection=get_collection,
    is_connected=is_connected,
    connected=True, # Default to true, will be verified via is_connected()
    start_time=_start_time
)
