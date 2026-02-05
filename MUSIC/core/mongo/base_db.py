import motor.motor_asyncio
import config
import time
from types import SimpleNamespace

# Create MongoDB client
client = motor.motor_asyncio.AsyncIOMotorClient(config.MONGO_URI)
database = client[config.DB_NAME]

async def is_connected():
    """Check if database is connected"""
    try:
        # Simple ping to check connection
        await database.command("ping")
        return True
    except Exception:
        return False

def get_collection(name: str):
    """Get a MongoDB collection"""
    return database[name]

# Export db object for compatibility with the rest of the app
db = SimpleNamespace(
    get_collection=get_collection,
    is_connected=is_connected,
    connected=True,
    start_time=time.time()
)
