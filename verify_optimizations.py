
import asyncio
from unittest.mock import MagicMock, AsyncMock
import sys
import os

# Mock the database and client before importing modules
mock_db = MagicMock()
mock_db.is_connected = AsyncMock(return_value=True)
mock_collection = MagicMock()
mock_db.get_collection.return_value = mock_collection

# Mock config
mock_config = MagicMock()
mock_config.MONGO_DB = "mongodb://localhost:27017"
mock_config.ADMIN_IDS = [123]
sys.modules['config'] = mock_config

# Mock MUSIC package to prevent __init__.py from running its loop
mock_music = MagicMock()
sys.modules['MUSIC'] = mock_music
sys.modules['MUSIC.core.mongo.base_db'] = MagicMock() # Will be overwritten by actual import if needed, but we want to control 'db'

# Add current dir to path
sys.path.append(os.getcwd())

async def test_optimizations():
    print("Testing optimizations...")

    # Now we can safely import
    import MUSIC.core.mongo.usersdb as usersdb
    usersdb.db = MagicMock()
    usersdb.db.users = AsyncMock()

    # Test get_users
    await usersdb.get_users()
    usersdb.db.users.distinct.assert_called_with("user", {"user": {"$gt": 0}})
    print("✅ get_users() uses distinct()")

    # Test get_user
    await usersdb.get_user(123)
    usersdb.db.users.find_one.assert_called_with({"user": 123})
    print("✅ get_user() uses find_one()")

    # Test UserDB optimizations
    from MUSIC.core.mongo.user_db import UserDB
    # Inject our mock db into the module
    import MUSIC.core.mongo.user_db as user_db_mod
    user_db_mod.db = mock_db

    mock_collection.count_documents = AsyncMock(return_value=10)

    count = await UserDB.count_users()
    mock_collection.count_documents.assert_called_with({})
    assert count == 10
    print("✅ UserDB.count_users() uses count_documents()")

    print("All optimization checks passed!")

if __name__ == "__main__":
    asyncio.run(test_optimizations())
