import os
from typing import List

class Config:
    # Bot Configuration
    API_ID = int(os.getenv("API_ID", 27169529))
    API_HASH = os.getenv("API_HASH", "5d67602a4e0bbfabe669c0febeaf63b6")
    BOT_TOKEN = os.getenv("BOT_TOKEN", "") # REDACTED

    # Owner & Admins
    OWNER_ID = int(os.getenv("OWNER_ID", 6441347235))
    BOT_OWNER_ID = int(os.getenv("BOT_OWNER_ID", 6441347235))
    ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", str(OWNER_ID)).split() if x]

    # Database
    MONGO_URI = os.getenv("MONGO_URI", "") # REDACTED
    DB_NAME = os.getenv("DB_NAME", "audio_bot")

# Global variables for easy access
API_ID = Config.API_ID
API_HASH = Config.API_HASH
BOT_TOKEN = Config.BOT_TOKEN
OWNER_ID = Config.OWNER_ID
BOT_OWNER_ID = Config.BOT_OWNER_ID
ADMIN_IDS = Config.ADMIN_IDS
MONGO_URI = Config.MONGO_URI
DB_NAME = Config.DB_NAME

# Backward compatibility
MONGO_DB = MONGO_URI

# Paths
DOWNLOAD_DIR = "downloads"
TEMP_DIR = "temp"
LOG_DIR = "logs"

# Bot Settings
MAX_CONCURRENT_WORKERS = 1
MAX_FILE_SIZE = 2 * 1024 * 1024 * 1024  # 2GB
SUPPORTED_AUDIO_FORMATS = ['.mp3', '.m4a', '.flac', '.wav', '.ogg', '.opus']
COMPRESSION_BITRATES = ['64k', '128k', '192k', '256k', '320k']

# Feature Extraction
ENABLE_AUDIO_FEATURES = True
EXTRACT_FEATURES = {
    'duration': True,
    'bitrate': True,
    'format': True,
    'channels': True,
    'sample_rate': True,
    'metadata': True
}

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = '{"time":"%(asctime)s","level":"%(levelname)s","module":"%(name)s","message":"%(message)s"}'

# Create directories
for directory in [DOWNLOAD_DIR, TEMP_DIR, LOG_DIR]:
    os.makedirs(directory, exist_ok=True)
