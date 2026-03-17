from typing import Dict, Optional, List, Any
from datetime import datetime
import config
from .base_db import db

# ------------------------------------------------------------------------- #
# PERFORMANCE OPTIMIZATION: Uses centralized database connection pooling
# and native MongoDB operations to reduce latency and memory overhead.
# ------------------------------------------------------------------------- #

def get_default_settings(user_id: int) -> Dict:
    """Get default settings"""
    return {
        "_id": user_id,
        "user_id": user_id,
        "compression": True,
        "bitrate": "128k",
        "upload_type": "audio",
        "thumb": None,
        "thumb_url": "",
        "rename_format": "{original}",
        "remove_text": "",
        "replace_txt": "",
        "to_replace": "",
        "replace_text": "",
        "replace_with": "",
        "suffix": "",
        "prefix": "",
        "caption": None,
        "caption_header": "",
        "caption_footer": "",
        "audio_track": "",
        "session": None,
        "chat_id": None,
        "clean_words": [],
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }

async def get_data(user_id: int) -> Dict:
    """Get user data in O(1) using targeted find_one"""
    settings_db = db.get_collection("settings_db", db_name="settings")
    data = await settings_db.find_one({"_id": user_id})
    
    if not data:
        default_settings = get_default_settings(user_id)
        await settings_db.insert_one(default_settings)
        return default_settings
    
    # Ensure all default fields exist in the returned data
    default_settings = get_default_settings(user_id)
    for key, value in default_settings.items():
        if key not in data:
            data[key] = value
    
    return data

async def update_settings(user_id: int, updates: Dict):
    """Update user settings using atomic update_one"""
    settings_db = db.get_collection("settings_db", db_name="settings")
    updates["updated_at"] = datetime.now()
    updates["_id"] = user_id
    
    await settings_db.update_one(
        {"_id": user_id},
        {"$set": updates},
        upsert=True
    )

async def set_thumbnail(user_id: int, thumb: str):
    """Set user thumbnail"""
    await update_settings(user_id, {"thumb": thumb, "thumb_url": thumb})

async def set_caption(user_id: int, caption: str):
    """Set user caption"""
    await update_settings(user_id, {"caption": caption})

async def replace_caption(user_id: int, replace_txt: str, to_replace: str):
    """Set replace caption settings"""
    await update_settings(user_id, {
        "replace_txt": replace_txt,
        "to_replace": to_replace,
        "replace_text": replace_txt,
        "replace_with": to_replace
    })

async def set_session(user_id: int, session: str):
    """Set user session"""
    await update_settings(user_id, {"session": session})

async def set_channel(user_id: int, chat_id: int):
    """Set user channel"""
    await update_settings(user_id, {"chat_id": chat_id})

async def clean_words(user_id: int, new_clean_words: List[str]):
    """Add clean words"""
    data = await get_data(user_id)
    if data and data.get("_id"):
        existing_words = data.get("clean_words", [])
        if existing_words is None:
            existing_words = []
        updated_words = list(set(existing_words + new_clean_words))
        await update_settings(user_id, {"clean_words": updated_words})
    else:
        await update_settings(user_id, {"clean_words": new_clean_words})

async def remove_clean_words(user_id: int, words_to_remove: List[str]):
    """Remove specific clean words"""
    data = await get_data(user_id)
    if data and data.get("_id"):
        existing_words = data.get("clean_words", [])
        updated_words = [word for word in existing_words if word not in words_to_remove]
        await update_settings(user_id, {"clean_words": updated_words})
    else:
        await update_settings(user_id, {"clean_words": []})

# ----------------------------------------------------------- #

async def all_words_remove(user_id: int):
    """Remove all clean words"""
    await update_settings(user_id, {"clean_words": None})

async def remove_thumbnail(user_id: int):
    """Remove thumbnail"""
    await update_settings(user_id, {"thumb": None, "thumb_url": ""})

async def remove_caption(user_id: int):
    """Remove caption"""
    await update_settings(user_id, {"caption": None})

async def remove_replace(user_id: int):
    """Remove replace settings"""
    await update_settings(user_id, {
        "replace_txt": None,
        "to_replace": None,
        "replace_text": "",
        "replace_with": ""
    })

async def remove_session(user_id: int):
    """Remove session"""
    await update_settings(user_id, {"session": None})

async def remove_channel(user_id: int):
    """Remove channel"""
    await update_settings(user_id, {"chat_id": None})
