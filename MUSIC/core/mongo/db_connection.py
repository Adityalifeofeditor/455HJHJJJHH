import logging
import sys
from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_URI, DB_NAME

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

mongo_client = None
db = None

async def connect_to_mongo():
    """
    Establishes a connection to the MongoDB database.
    If the connection fails, it logs a critical error and exits the bot.
    """
    global mongo_client, db
    logger.info("Attempting to connect to MongoDB...")
    try:
        mongo_client = AsyncIOMotorClient(MONGO_URI)
        # The ismaster command is cheap and does not require auth.
        await mongo_client.admin.command('ismaster')
        db = mongo_client[DB_NAME]
        logger.info("✅ Successfully connected to MongoDB.")
    except Exception as e:
        logger.critical(f"❌ Failed to connect to MongoDB: {e}", exc_info=True)
        logger.critical("The bot cannot function without a database. Shutting down.")
        sys.exit(1) # Exit the bot with a non-zero status code

def get_collection(name: str):
    """
    Returns a collection from the database.
    This should only be called after a successful connection is established.
    """
    if db is not None:
        return db[name]

    logger.critical("Database not connected. Cannot get collection.")
    # This part should ideally not be reached if the startup sequence is correct.
    sys.exit(1)
