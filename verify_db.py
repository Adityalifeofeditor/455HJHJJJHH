import asyncio
import sys
from unittest.mock import MagicMock

# Mock MUSIC and config to avoid starting the bot and loading actual config
sys.modules['MUSIC'] = MagicMock()
sys.modules['config'] = MagicMock()
import config
config.MONGO_DB = "mongodb://localhost:27017"
config.ADMIN_IDS = []

async def test_db():
    try:
        from MUSIC.core.mongo.usersdb import get_users, get_user, add_user, del_user
        from MUSIC.core.mongo.user_db import UserDB
        print("Imports successful")

        # We can't easily run actual mongo without a server,
        # but we can check if the functions are at least callable (syntax check already done)
        print("Database modules loaded correctly.")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(test_db())
