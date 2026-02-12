import motor.motor_asyncio
import config
import time
import logging
from types import SimpleNamespace

# Re-export for backward compatibility
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Initialize motor client
# Using config.MONGO_URI and config.DB_NAME as per project settings
_client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
_db = _client[config.DB_NAME]
_start_time = time.time()

async def is_connected():
    """Check if database is connected"""
    try:
        # The ping command is cheap and does not require auth
        await _client.admin.command('ping')
        db.connected = True
        return True
    except Exception as e:
        logger.error(f"Database connection error: {e}")
        db.connected = False
        return False

def get_collection(name: str):
    """Get a MongoDB collection"""
    return _db[name]

# Centralized database object for backward compatibility
# Adheres to the NO classes rule by using SimpleNamespace
db = SimpleNamespace(
    is_connected=is_connected,
    get_collection=get_collection,
    start_time=_start_time,
    connected=False
)
