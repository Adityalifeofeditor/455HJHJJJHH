import motor.motor_asyncio
from config import MONGO_URI, DB_NAME
import logging
import time
from types import SimpleNamespace

logger = logging.getLogger(__name__)

# --- Database Initialization --- #

# Initialize client and database handle
# Note: Motor's client can be initialized without an active loop
client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
_db_handle = client[DB_NAME]
_start_time = time.time()

async def is_connected():
    """Check if database is connected"""
    try:
        await client.admin.command('ping')
        return True
    except Exception as e:
        logger.error(f"Database connection check failed: {e}")
        return False

def get_collection(name):
    """Get a collection handle"""
    return _db_handle[name]

# Exported 'db' object for compatibility with other modules
db = SimpleNamespace(
    is_connected=is_connected,
    get_collection=get_collection,
    start_time=_start_time,
    connected=True  # Simplified for sync access, actual check is via is_connected()
)

# ----------------------------------------------------------- #
# Note: Audio extraction logic has been moved to extractor.py
# ----------------------------------------------------------- #
