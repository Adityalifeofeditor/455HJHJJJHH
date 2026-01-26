from datetime import datetime
import logging
from typing import Dict, List, Any, Optional

from motor.motor_asyncio import AsyncIOMotorCollection
from config import ADMIN_IDS
from .base_db import get_collection

logger = logging.getLogger(__name__)

# ---------------- USER FUNCTIONS ---------------- #

async def get_user(user_id: int) -> Optional[Dict[str, Any]]:
    try:
        users_collection: AsyncIOMotorCollection | None = get_collection("users")
        if users_collection is None:
            return None

        return await users_collection.find_one({"user_id": user_id})

    except Exception as e:
        logger.error(f"Error getting user {user_id}: {e}")
        return None


async def create_user(user_id: int, username: Optional[str] = None) -> Optional[Dict[str, Any]]:
    try:
        users_collection: AsyncIOMotorCollection | None = get_collection("users")
        if users_collection is None:
            return None

        user_data = {
            "user_id": user_id,
            "username": username,
            "is_admin": user_id in ADMIN_IDS,
            "is_premium": False,
            "is_banned": False,
            "download_count": 0,
            "total_size_processed": 0,
            "joined_at": datetime.utcnow(),
            "last_active": datetime.utcnow(),
        }

        await users_collection.update_one(
            {"user_id": user_id},
            {"$set": user_data},
            upsert=True
        )

        logger.info(f"User created/updated: {user_id}")
        return user_data

    except Exception as e:
        logger.error(f"Error creating user {user_id}: {e}")
        return None


async def update_user_stats(user_id: int, file_size: int) -> None:
    try:
        users_collection: AsyncIOMotorCollection | None = get_collection("users")
        if users_collection is None:
            return

        await users_collection.update_one(
            {"user_id": user_id},
            {
                "$inc": {
                    "download_count": 1,
                    "total_size_processed": file_size,
                },
                "$set": {"last_active": datetime.utcnow()},
            }
        )

    except Exception as e:
        logger.error(f"Error updating stats for user {user_id}: {e}")


async def get_all_users() -> List[Dict[str, Any]]:
    try:
        users_collection: AsyncIOMotorCollection | None = get_collection("users")
        if users_collection is None:
            return []

        return await users_collection.find({}).to_list(length=None)

    except Exception as e:
        logger.error(f"Error retrieving all users: {e}")
        return []


async def get_user_stats(user_id: int) -> Dict[str, Any]:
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
        "last_active": user.get("last_active"),
    }
