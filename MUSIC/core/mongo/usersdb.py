from .base_db import db
import logging

logger = logging.getLogger(__name__)

# Use the centralized db singleton but target the 'users' database for legacy compatibility
collection = db.get_db("users").users

async def get_users():
    """Get all user IDs - Optimized using distinct"""
    try:
        return await collection.distinct("user", {"user": {"$gt": 0}})
    except Exception as e:
        logger.error(f"Error in get_users: {e}")
        return []

async def get_user(user_id: int):
    """Check if user exists - Optimized O(1)"""
    try:
        user = await collection.find_one({"user": user_id})
        return bool(user)
    except Exception as e:
        logger.error(f"Error in get_user: {e}")
        return False
    
async def add_user(user_id: int):
    """Add user - Optimized with upsert"""
    try:
        await collection.update_one(
            {"user": user_id},
            {"$set": {"user": user_id}},
            upsert=True
        )
    except Exception as e:
        logger.error(f"Error in add_user: {e}")

async def del_user(user_id: int):
    """Delete user - Optimized"""
    try:
        await collection.delete_one({"user": user_id})
    except Exception as e:
        logger.error(f"Error in del_user: {e}")
