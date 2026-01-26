from datetime import datetime
import logging
from typing import Dict, List, Any, Optional

from motor.motor_asyncio import AsyncIOMotorCollection
from config import ADMIN_IDS  # Assuming ADMIN_IDS is in a root config.py
from .base_db import get_collection

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- User Management Functions ---

async def get_user(user_id: int) -> Optional[Dict[str, Any]]:
    """
    Retrieves a user from the database by their user ID.

    Args:
        user_id: The ID of the user to retrieve.

    Returns:
        A dictionary representing the user, or None if not found or on error.
    """
    try:
        users_collection: AsyncIOMotorCollection = get_collection("users")
        user = await users_collection.find_one({"user_id": user_id})
        return user
    except Exception as e:
        logger.error(f"Error getting user {user_id}: {e}")
        return None

async def create_user(user_id: int, username: Optional[str] = None) -> Dict[str, Any]:
    """
    Creates or updates a user in the database.

    Args:
        user_id: The user's ID.
        username: The user's username (optional).

    Returns:
        A dictionary representing the newly created or updated user.
    """
    try:
        users_collection: AsyncIOMotorCollection = get_collection("users")
        user_data = {
            "user_id": user_id,
            "username": username,
            "is_admin": user_id in ADMIN_IDS,
            "is_premium": False,
            "is_banned": False,
            "download_count": 0,
            "total_size_processed": 0,
            "joined_at": datetime.now(),
            "last_active": datetime.now()
        }
        await users_collection.update_one(
            {"user_id": user_id},
            {"$set": user_data},
            upsert=True
        )
        logger.info(f"Created or updated user: {user_id}")
        return user_data
    except Exception as e:
        logger.error(f"Error creating user {user_id}: {e}")
        return {}

async def update_user_stats(user_id: int, file_size: int) -> None:
    """
    Updates a user's download stats and last active time.

    Args:
        user_id: The ID of the user to update.
        file_size: The size of the file processed.
    """
    try:
        users_collection: AsyncIOMotorCollection = get_collection("users")
        await users_collection.update_one(
            {"user_id": user_id},
            {
                "$inc": {
                    "download_count": 1,
                    "total_size_processed": file_size
                },
                "$set": {"last_active": datetime.now()}
            }
        )
    except Exception as e:
        logger.error(f"Error updating stats for user {user_id}: {e}")

async def get_all_users() -> List[Dict[str, Any]]:
    """
    Retrieves all users from the database.

    Returns:
        A list of all user documents.
    """
    try:
        users_collection: AsyncIOMotorCollection = get_collection("users")
        return await users_collection.find({}).to_list(length=None)
    except Exception as e:
        logger.error(f"Error retrieving all users: {e}")
        return []

async def get_user_stats(user_id: int) -> Dict[str, Any]:
    """
    Retrieves detailed statistics for a specific user.

    Args:
        user_id: The ID of the user.

    Returns:
        A dictionary containing user statistics.
    """
    user = await get_user(user_id)
    if not user:
        return {}

    return {
        "user_id": user.get("user_id"),
        "username": user.get("username"),
        "download_count": user.get("download_count", 0),
        "total_size_processed": user.get("total_size_processed", 0),
        "is_premium": user.get("is_premium", False),
        "is_banned": user.get("is_banned", False),
        "joined_at": user.get("joined_at"),
        "last_active": user.get("last_active")
    }
