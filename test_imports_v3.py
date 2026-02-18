import sys
from unittest.mock import MagicMock, AsyncMock

# Mock pyrogram
pyrogram = MagicMock()
pyrogram.Client = MagicMock()
# Make app.start() an AsyncMock
app_mock = pyrogram.Client.return_value
app_mock.start = AsyncMock()
app_mock.get_me = AsyncMock(return_value=MagicMock(id=123, username="bot", first_name="Bot", last_name=None))

sys.modules["pyrogram"] = pyrogram
sys.modules["pyrogram.enums"] = MagicMock()
sys.modules["pyrogram.errors"] = MagicMock()
sys.modules["pyrogram.types"] = MagicMock()

import os
sys.path.append(os.getcwd())

try:
    from MUSIC.core.mongo.base_db import AudioFeatureExtractor, db
    print("Import base_db successful!")

    from MUSIC.core.mongo.user_db import UserDB
    print("Import user_db successful!")

    from MUSIC.modules.admin import AdminHandler
    print("Import admin successful!")

except Exception as e:
    print(f"Import failed: {e}")
    import traceback
    traceback.print_exc()
