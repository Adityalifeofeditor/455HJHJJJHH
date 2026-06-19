import asyncio
import unittest
from unittest.mock import MagicMock, AsyncMock, patch
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

# Mock modules that cause issues during import
# We mock pyrogram because MUSIC/__init__.py imports it
mock_pyrogram = MagicMock()
sys.modules['pyrogram'] = mock_pyrogram
sys.modules['pyrogram.enums'] = MagicMock()

# Setup config mock
mock_config = MagicMock()
sys.modules['config'] = mock_config
mock_config.MONGO_URI = "mongodb://localhost:27017"
mock_config.DB_NAME = "test_db"
mock_config.ADMIN_IDS = [123]

# Mock motor.motor_asyncio
sys.modules['motor'] = MagicMock()
sys.modules['motor.motor_asyncio'] = MagicMock()

class TestDatabaseOptimizations(unittest.IsolatedAsyncioTestCase):

    async def test_usersdb_optimization(self):
        # Mock the collection
        mock_col = AsyncMock()

        # Patch the 'db' singleton in base_db
        with patch('MUSIC.core.mongo.base_db.db') as mock_db:
            mock_db.get_collection.return_value = mock_col

            from MUSIC.core.mongo import usersdb
            # Ensure usersdb uses our mock_col
            usersdb.collection = mock_col

            # Test get_user
            mock_col.find_one.return_value = {"user": 1}
            res = await usersdb.get_user(1)
            self.assertTrue(res)
            mock_col.find_one.assert_called_with({"user": 1})

            # Test add_user
            await usersdb.add_user(2)
            mock_col.update_one.assert_called_once()
            args, kwargs = mock_col.update_one.call_args
            self.assertEqual(args[0], {"user": 2})
            self.assertTrue(kwargs['upsert'])

    async def test_user_db_optimization(self):
        mock_col = AsyncMock()

        with patch('MUSIC.core.mongo.base_db.db') as mock_db:
            mock_db.get_collection.return_value = mock_col

            from MUSIC.core.mongo.user_db import UserDB

            # Test count_users
            mock_col.count_documents.return_value = 10
            count = await UserDB.count_users({"is_premium": True})
            self.assertEqual(count, 10)
            mock_col.count_documents.assert_called_with({"is_premium": True})

            # Test create_user (upsert)
            await UserDB.create_user(123, "testuser")
            mock_col.update_one.assert_called_once()
            args, kwargs = mock_col.update_one.call_args
            self.assertEqual(args[0], {"user_id": 123})
            self.assertTrue(kwargs['upsert'])

if __name__ == '__main__':
    # Prevent MUSIC/__init__.py from running its loop
    with patch('asyncio.get_event_loop'):
        with patch('MUSIC.bot_info', return_value=AsyncMock()()):
             unittest.main()
