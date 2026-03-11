import os
from typing import List

# Bot Configuration
API_ID = int(os.getenv("API_ID", 27169529))
API_HASH = os.getenv("API_HASH", "5d67602a4e0bbfabe669c0febeaf63b6")
BOT_TOKEN = os.getenv("BOT_TOKEN", "8574806355:AAGOXL5nDpzMvaEdhBAR_4vw3N2NXDABuJs")

# Owner & Admins
OWNER_ID = int(os.getenv("OWNER_ID", 6441347235))
BOT_OWNER_ID = int(os.getenv("BOT_OWNER_ID", 6441347235))
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", str(OWNER_ID)).split() if x]

# Database
MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://adam822728:iP9ESt5vyfwDRxNB@cluster0.r82vfuz.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
DB_NAME = os.getenv("DB_NAME", "audio_bot")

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

# Centralized Configuration Class for compatibility
class Config:
    API_ID = API_ID
    API_HASH = API_HASH
    BOT_TOKEN = BOT_TOKEN
    OWNER_ID = OWNER_ID
    BOT_OWNER_ID = BOT_OWNER_ID
    ADMIN_IDS = ADMIN_IDS
    MONGO_URI = MONGO_URI
    DB_NAME = DB_NAME
    DOWNLOAD_DIR = DOWNLOAD_DIR
    TEMP_DIR = TEMP_DIR
    LOG_DIR = LOG_DIR

# Alias for legacy database modules
MONGO_DB = MONGO_URI

# Create directories
for directory in [DOWNLOAD_DIR, TEMP_DIR, LOG_DIR]:
    os.makedirs(directory, exist_ok=True)
