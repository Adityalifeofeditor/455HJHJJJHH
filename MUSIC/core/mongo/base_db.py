import logging
import motor.motor_asyncio
from types import SimpleNamespace
import config
from datetime import datetime

# Re-export for backward compatibility
from MUSIC.core.extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Persistent client for connection pooling
_client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
_db = _client[config.DB_NAME]

# Centralized database interface
db = SimpleNamespace(
    client=_client,
    db=_db,
    start_time=datetime.now().timestamp(),
    get_collection=lambda name: _db[name],
    is_connected=lambda: True # motor is lazy, so we assume connected unless we hit an error
)

# Export for compatibility
def get_collection(name: str):
    return _db[name]

async def is_connected():
    try:
        await _client.admin.command('ping')
        return True
    except Exception:
        return False
