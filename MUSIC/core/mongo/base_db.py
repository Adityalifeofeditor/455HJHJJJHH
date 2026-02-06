import motor.motor_asyncio
import config
from types import SimpleNamespace
import logging
# Maintain backward compatibility by importing these from the proper location
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Centralized MongoDB Client
_client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
_db = _client[config.DB_NAME]

async def _is_connected():
    """Check if database is connected"""
    try:
        # The ping command is cheap and does not require auth
        await _db.command('ping')
        return True
    except Exception as e:
        logger.error(f"Database connection check failed: {e}")
        return False

def _get_collection(name: str):
    """Get a MongoDB collection"""
    return _db[name]

# Centralized db object for compatibility across modules
db = SimpleNamespace(
    get_collection=_get_collection,
    is_connected=_is_connected
)
