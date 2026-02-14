from types import SimpleNamespace
from motor.motor_asyncio import AsyncIOMotorClient
import config
from ..extractor import AudioFeatures, AudioFeatureExtractor

# Persistent client
_client = AsyncIOMotorClient(config.MONGO_URI)
_db = _client[config.DB_NAME]

async def is_connected() -> bool:
    """Check if MongoDB is connected"""
    try:
        await _client.admin.command('ping')
        return True
    except Exception:
        return False

def get_collection(name: str):
    """Get a collection by name"""
    return _db[name]

# Centralized database object for backward compatibility
db = SimpleNamespace(
    get_collection=get_collection,
    is_connected=is_connected,
    client=_client,
    connected=True
)
