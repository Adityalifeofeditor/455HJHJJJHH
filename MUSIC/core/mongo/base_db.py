from motor.motor_asyncio import AsyncIOMotorClient
from types import SimpleNamespace
import config
import logging
from ..extractor import AudioFeatures, AudioFeatureExtractor

logger = logging.getLogger(__name__)

# Initialize MongoDB Client
mongo_client = AsyncIOMotorClient(config.MONGO_URI)
db_instance = mongo_client.get_database(config.DB_NAME)

# Database namespace
db = SimpleNamespace(
    get_collection=lambda name: db_instance.get_collection(name),
    is_connected=None, # Set below
    connected=True,
    client=mongo_client
)

async def is_connected():
    """Check if database is connected"""
    try:
        await db_instance.command("ping")
        db.connected = True
        return True
    except Exception as e:
        logger.error(f"Database connection error: {e}")
        db.connected = False
        return False

# Assign the async function
db.is_connected = is_connected

# Export for backward compatibility
__all__ = ['db', 'AudioFeatures', 'AudioFeatureExtractor']
