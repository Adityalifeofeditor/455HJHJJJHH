import sys
from unittest.mock import MagicMock

# Mock pyrogram before importing MUSIC
sys.modules["pyrogram"] = MagicMock()
sys.modules["pyrogram.enums"] = MagicMock()
sys.modules["pyrogram.errors"] = MagicMock()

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
