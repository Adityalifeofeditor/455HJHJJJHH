from datetime import datetime
import logging
from typing import Dict, List, Any

from motor.motor_asyncio import AsyncIOMotorCollection
from .base_db import get_collection

logger = logging.getLogger(__name__)

# --- Default Settings ---
def _get_default_settings(user_id: int) -> Dict[str, Any]:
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
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }

# --- Core Functions ---
async def get_user_settings(user_id: int) -> Dict[str, Any]:
    try:
        settings_collection: AsyncIOMotorCollection | None = get_collection("settings")
        if settings_collection is None:
            logger.error(f"Cannot get settings collection for user {user_id}, DB not connected.")
            return _get_default_settings(user_id)

        user_data = await settings_collection.find_one({"_id": user_id})
        default_settings = _get_default_settings(user_id)

        if not user_data:
            await settings_collection.insert_one(default_settings)
            return default_settings

        # Merge defaults with existing data
        return {**default_settings, **user_data}

    except Exception as e:
        logger.error(f"Error getting settings for user {user_id}: {e}")
        return _get_default_settings(user_id)

async def update_user_settings(user_id: int, updates: Dict[str, Any]) -> bool:
    try:
        settings_collection: AsyncIOMotorCollection | None = get_collection("settings")
        if settings_collection is None:
            logger.error(f"Cannot update settings for user {user_id}, DB not connected.")
            return False

        updates["updated_at"] = datetime.utcnow()
        await settings_collection.update_one({"_id": user_id}, {"$set": updates}, upsert=True)
        logger.info(f"Updated settings for user {user_id}: {list(updates.keys())}")
        return True
    except Exception as e:
        logger.error(f"Error updating settings for user {user_id}: {e}")
        return False

# --- Convenience Functions ---
async def set_thumbnail(user_id: int, thumb_url: str) -> bool:
    return await update_user_settings(user_id, {"thumb_url": thumb_url})

async def remove_thumbnail(user_id: int) -> bool:
    return await update_user_settings(user_id, {"thumb_url": ""})

async def set_caption(user_id: int, caption: str) -> bool:
    return await update_user_settings(user_id, {"caption": caption})

async def remove_caption(user_id: int) -> bool:
    return await update_user_settings(user_id, {"caption": None})

async def add_clean_words(user_id: int, new_words: List[str]) -> bool:
    try:
        settings = await get_user_settings(user_id)
        existing_words = set(settings.get("clean_words", []))
        updated_words = list(existing_words.union(set(new_words)))
        return await update_user_settings(user_id, {"clean_words": updated_words})
    except Exception as e:
        logger.error(f"Error adding clean words for user {user_id}: {e}")
        return False

async def remove_clean_words(user_id: int, words_to_remove: List[str]) -> bool:
    try:
        settings = await get_user_settings(user_id)
        updated_words = [w for w in settings.get("clean_words", []) if w not in words_to_remove]
        return await update_user_settings(user_id, {"clean_words": updated_words})
    except Exception as e:
        logger.error(f"Error removing clean words for user {user_id}: {e}")
        return False

async def clear_all_clean_words(user_id: int) -> bool:
    return await update_user_settings(user_id, {"clean_words": []})
