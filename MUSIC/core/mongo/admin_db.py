from datetime import datetime
import logging
from typing import Dict, List, Any

from motor.motor_asyncio import AsyncIOMotorCollection
from .base_db import get_collection

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Admin Settings Functions ---

async def get_admin_settings() -> Dict[str, Any]:
    """
    Retrieves admin settings from the database.

    Returns:
        A dictionary of admin settings with defaults.
    """
    try:
        admin_collection: AsyncIOMotorCollection = get_collection("admin")
        settings = {}
        async for setting in admin_collection.find({}):
            settings[setting["key"]] = setting.get("value")

        # Ensure defaults are set if missing
        if "free_mode" not in settings:
            settings["free_mode"] = True
        
        return settings
    except Exception as e:
        logger.error(f"Error getting admin settings: {e}")
        # Return default settings on error
        return {"free_mode": True}

async def update_admin_setting(key: str, value: Any) -> bool:
    """
    Updates a specific admin setting in the database.

    Args:
        key: The setting key to update.
        value: The new value for the setting.

    Returns:
        True if the update was successful, False otherwise.
    """
    try:
        admin_collection: AsyncIOMotorCollection = get_collection("admin")
        await admin_collection.update_one(
            {"key": key},
            {"$set": {"value": value, "updated_at": datetime.now()}},
            upsert=True
        )
        logger.info(f"Admin setting '{key}' updated successfully.")
        return True
    except Exception as e:
        logger.error(f"Error updating admin setting '{key}': {e}")
        return False

# --- User Status Functions ---

async def get_premium_users() -> List[Dict[str, Any]]:
    """

    Retrieves all premium users from the database.
    Returns:
        A list of user documents for premium users.
    """
    try:
        users_collection: AsyncIOMotorCollection = get_collection("users")
        return await users_collection.find({"is_premium": True}).to_list(length=None)
    except Exception as e:
        logger.error(f"Error retrieving premium users: {e}")
        return []

async def get_banned_users() -> List[Dict[str, Any]]:
    """
    Retrieves all banned users from the database.

    Returns:
        A list of user documents for banned users.
    """
    try:
        users_collection: AsyncIOMotorCollection = get_collection("users")
        return await users_collection.find({"is_banned": True}).to_list(length=None)
    except Exception as e:
        logger.error(f"Error retrieving banned users: {e}")
        return []
