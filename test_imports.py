import sys
import os
sys.path.append(os.getcwd())
try:
    from MUSIC.core.mongo.base_db import AudioFeatureExtractor, db
    print("Import successful!")
    print(f"db type: {type(db)}")
except Exception as e:
    print(f"Import failed: {e}")
    import traceback
    traceback.print_exc()
