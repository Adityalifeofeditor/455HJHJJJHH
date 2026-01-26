import logging
from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_DB

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

try:
    mongo_client = AsyncIOMotorClient(MONGO_DB)
    db = mongo_client.get_database()
    logger.info("Successfully connected to MongoDB.")
except Exception as e:
    logger.error(f"Failed to connect to MongoDB: {e}", exc_info=True)
    mongo_client = None
    db = None

def get_collection(name: str):
    """Returns a collection from the database."""
    if db is not None:
        return db[name]
    logger.error("Database not connected. Cannot get collection.")
    return None
