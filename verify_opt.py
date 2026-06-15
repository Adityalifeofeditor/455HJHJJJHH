
import asyncio
import sys
from unittest.mock import MagicMock, AsyncMock, patch

# Mock config
mock_config = MagicMock()
mock_config.MONGO_URI = "mongodb://localhost:27017"
mock_config.DB_NAME = "test_db"
sys.modules['config'] = mock_config

# Mock motor
mock_motor = MagicMock()
mock_client = MagicMock()
mock_db = MagicMock()
mock_collection = MagicMock()

mock_motor.motor_asyncio.AsyncIOMotorClient.return_value = mock_client
mock_client.__getitem__.return_value = mock_db
mock_db.__getitem__.return_value = mock_collection
sys.modules['motor'] = mock_motor
sys.modules['motor.motor_asyncio'] = mock_motor.motor_asyncio

# Mock pyrogram
mock_pyrogram = MagicMock()
sys.modules['pyrogram'] = mock_pyrogram
sys.modules['pyrogram.types'] = MagicMock()
sys.modules['pyrogram.enums'] = MagicMock()
sys.modules['pyrogram.filters'] = MagicMock()

async def test_optimizations():
    print("Testing optimizations...")

    # Use patch to prevent MUSIC.__init__ from executing bot_info()
    mock_loop = MagicMock()
    with patch('asyncio.get_event_loop', return_value=mock_loop):
        # 1. Test Database class restoration
        from MUSIC.core.mongo.base_db import Database, db

        # Mock ping
        mock_client.admin.command = AsyncMock(return_value={"ok": 1})

        is_conn = await db.is_connected()
        print(f"Database connected: {is_conn}")
        assert is_conn is True

        # 2. Test UserDB.count_users
        from MUSIC.core.mongo.user_db import UserDB

        # Mock count_documents
        mock_collection.count_documents = AsyncMock(return_value=10)

        count = await UserDB.count_users({"is_premium": True})
        print(f"User count (mocked): {count}")
        assert count == 10
        mock_collection.count_documents.assert_called_with({"is_premium": True})

        # 3. Test AdminHandler.get_system_stats (partial)
        from MUSIC.modules.admin import AdminHandler

        app = MagicMock()
        handler = AdminHandler(app)

        # Mock dependencies for get_system_stats
        import psutil
        psutil.cpu_percent = MagicMock(return_value=10.0)
        psutil.virtual_memory = MagicMock(return_value=MagicMock(percent=50.0, used=4*1024**3, total=8*1024**3))
        psutil.disk_usage = MagicMock(return_value=MagicMock(percent=30.0, used=100*1024**3, total=500*1024**3))
        psutil.Process = MagicMock(return_value=MagicMock())
        psutil.net_io_counters = MagicMock(return_value=MagicMock(bytes_sent=1000, bytes_recv=2000))

        # Mock UserDB.count_users for the handler
        with patch('MUSIC.core.mongo.user_db.UserDB.count_users', new_callable=AsyncMock) as mocked_count:
            mocked_count.side_effect = [100, 20, 5]
            stats = await handler.get_system_stats()
            print(f"System stats: {stats}")

            assert stats['total_users'] == 100
            assert stats['total_premium'] == 20
            assert stats['total_banned'] == 5

    print("All tests passed!")

if __name__ == "__main__":
    asyncio.run(test_optimizations())
