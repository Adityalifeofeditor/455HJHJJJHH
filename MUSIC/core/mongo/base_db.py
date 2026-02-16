import motor.motor_asyncio
import config
import time
import logging
from types import SimpleNamespace
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Persistent client and database connection
client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
_db = client[config.DB_NAME]

# Centralized database interface
db = SimpleNamespace(
    client=client,
    connected=True,
    start_time=time.time(),
    get_collection=lambda name: _db[name],
    is_connected=lambda: db.connected
)

async def check_connection():
    """Check if database is connected"""
    try:
        await client.admin.command('ping')
        db.connected = True
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        db.connected = False
    return db.connected

# Re-expose features for backward compatibility
__all__ = ['db', 'check_connection', 'AudioFeatures', 'AudioFeatureExtractor']
