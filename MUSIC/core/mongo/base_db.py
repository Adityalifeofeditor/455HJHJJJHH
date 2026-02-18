import logging
import time
from types import SimpleNamespace
from motor.motor_asyncio import AsyncIOMotorClient
import config
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Initialize the MongoDB client
_client = AsyncIOMotorClient(config.MONGO_URI)

# Database connection state
_start_time = time.time()

def get_collection(name: str):
    return _client[config.DB_NAME][name]

async def is_connected() -> bool:
    try:
        await _client.admin.command('ping')
        return True
    except Exception as e:
        logger.error(f"Database connection error: {e}")
        return False

# Export db object for compatibility using SimpleNamespace as per memory
db = SimpleNamespace(
    client=_client,
    get_collection=get_collection,
    is_connected=is_connected,
    connected=True, # Default to True, updated dynamically by is_connected callers if they want
    start_time=_start_time
)
