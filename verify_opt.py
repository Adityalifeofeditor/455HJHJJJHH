import asyncio
import unittest
from unittest.mock import MagicMock, AsyncMock, patch
import sys
import os

# Mock motor and other dependencies
sys.modules['motor'] = MagicMock()
sys.modules['motor.motor_asyncio'] = MagicMock()
sys.modules['pyrogram'] = MagicMock()
sys.modules['pyrogram.enums'] = MagicMock()
sys.modules['psutil'] = MagicMock()

# Avoid running MUSIC.__init__ code that calls run_until_complete
with patch('asyncio.get_event_loop'), patch('pyrogram.Client'):
    import MUSIC.core.mongo.base_db as base_db
    import MUSIC.core.mongo.user_db as user_db

class TestOptimizations(unittest.IsolatedAsyncioTestCase):
    async def test_database_connectivity(self):
        db = base_db.db
        # Mock ping command
        db.db.command = AsyncMock(return_value={"ok": 1.0})

        # Test connection
        is_connected = await db.is_connected()
        self.assertTrue(is_connected)
        db.db.command.assert_called_with("ping")

    async def test_userdb_optimization(self):
        db = base_db.db
        UserDB = user_db.UserDB

        # Mock is_connected
        db.is_connected = AsyncMock(return_value=True)

        # Mock collection and count_documents
        mock_collection = AsyncMock()
        mock_collection.count_documents = AsyncMock(return_value=100)
        db.get_collection = MagicMock(return_value=mock_collection)

        # Test optimized count
        count = await UserDB.count_users({"is_premium": True})
        self.assertEqual(count, 100)
        mock_collection.count_documents.assert_called_with({"is_premium": True})

if __name__ == '__main__':
    unittest.main()
