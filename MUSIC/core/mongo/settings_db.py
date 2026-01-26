from datetime import datetime
import logging
from typing import Dict, List, Any, Optional

from motor.motor_asyncio import AsyncIOMotorCollection
from .base_db import get_collection

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Default Settings ---

def _get_default_settings(user_id: int) -> Dict[str, Any]:
    """
    Returns a dictionary with the default user settings.
    """
    return {
        "_id": user_id,
        "user_id": user_id,
        "compression": True,
        "bitrate": "128k",
        "upload_type": "audio",
        "thumb_url": "",
        "rename_format": "{original}",
        "caption": None,
        "clean_words": [],
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }

# --- Core Settings Functions ---

async def get_user_settings(user_id: int) -> Dict[str, Any]:
    """
    Retrieves a user's settings, creating them if they don't exist.
    """
    try:
        settings_collection: AsyncIOMotorCollection = get_collection("settings")
        user_data = await settings_collection.find_one({"_id": user_id})

        default_settings = _get_default_settings(user_id)

        if not user_data:
            await settings_collection.insert_one(default_settings)
            return default_settings

        # Merge defaults with existing data to ensure all keys are present
        return {**default_settings, **user_data}

    except Exception as e:
        logger.error(f"Error getting settings for user {user_id}: {e}")
        return _get_default_settings(user_id) # Return defaults on error

async def update_user_settings(user_id: int, updates: Dict[str, Any]) -> bool:
    """
    Updates a user's settings with the provided key-value pairs.
    """
    try:
        settings_collection: AsyncIOMotorCollection = get_collection("settings")
        updates["updated_at"] = datetime.now()

        await settings_collection.update_one(
            {"_id": user_id},
            {"$set": updates},
            upsert=True
        )
        logger.info(f"Updated settings for user {user_id}: {list(updates.keys())}")
        return True
    except Exception as e:
        logger.error(f"Error updating settings for user {user_id}: {e}")
        return False

# --- Specific Setting Modifiers ---

async def set_thumbnail(user_id: int, thumb_url: str) -> bool:
    """Sets the user's thumbnail URL."""
    return await update_user_settings(user_id, {"thumb_url": thumb_url})

async def remove_thumbnail(user_id: int) -> bool:
    """Removes the user's thumbnail URL."""
    return await update_user_settings(user_id, {"thumb_url": ""})

async def set_caption(user_id: int, caption: str) -> bool:
    """Sets the user's custom caption."""
    return await update_user_settings(user_id, {"caption": caption})

async def remove_caption(user_id: int) -> bool:
    """Removes the user's custom caption."""
    return await update_user_settings(user_id, {"caption": None})

async def add_clean_words(user_id: int, new_words: List[str]) -> bool:
    """Adds words to the user's clean list, ensuring no duplicates."""
    try:
        settings = await get_user_settings(user_id)
        existing_words = set(settings.get("clean_words", []))
        updated_words = list(existing_words.union(set(new_words)))
        return await update_user_settings(user_id, {"clean_words": updated_words})
    except Exception as e:
        logger.error(f"Error adding clean words for user {user_id}: {e}")
        return False

async def remove_clean_words(user_id: int, words_to_remove: List[str]) -> bool:
    """Removes specific words from the user's clean list."""
    try:
        settings = await get_user_settings(user_id)
        updated_words = [w for w in settings.get("clean_words", []) if w not in words_to_remove]
        return await update_user_settings(user_id, {"clean_words": updated_words})
    except Exception as e:
        logger.error(f"Error removing clean words for user {user_id}: {e}")
        return False

async def clear_all_clean_words(user_id: int) -> bool:
    """Removes all words from the user's clean list."""
    return await update_user_settings(user_id, {"clean_words": []})
