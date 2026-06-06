from .base_db import db
import logging

logger = logging.getLogger(__name__)

# Standard collection for users
users_col = db.get_collection("users")

# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs (highly inefficient if used for counting only)"""
    try:
        # Use distinct for server-side aggregation of IDs
        user_ids = await users_col.distinct("user_id")
        # For backward compatibility, check both keys
        user_legacy_ids = await users_col.distinct("user")
        return list(set(user_ids + [uid for uid in user_legacy_ids if uid]))
    except Exception as e:
        logger.error(f"Error getting users: {e}")
        return []

# ----------------------------------------------------------- #

async def get_user(user_id: int):
    """Check if user exists (O(1) database operation)"""
    try:
        user = await users_col.find_one({"$or": [{"user_id": user_id}, {"user": user_id}]})
        return bool(user)
    except Exception as e:
        logger.error(f"Error checking user: {e}")
        return False
    
# ----------------------------------------------------------- #

async def add_user(user_id: int):
    """Add user (O(1) upsert)"""
    try:
        await users_col.update_one(
            {"$or": [{"user_id": user_id}, {"user": user_id}]},
            {"$set": {"user_id": user_id, "user": user_id}},
            upsert=True
        )
    except Exception as e:
        logger.error(f"Error adding user: {e}")

# ----------------------------------------------------------- #

async def del_user(user_id: int):
    """Delete user (O(1) delete)"""
    try:
        await users_col.delete_many({"$or": [{"user_id": user_id}, {"user": user_id}]})
    except Exception as e:
        logger.error(f"Error deleting user: {e}")
