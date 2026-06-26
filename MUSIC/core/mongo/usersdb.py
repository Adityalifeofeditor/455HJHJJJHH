from .base_db import db
import logging

logger = logging.getLogger(__name__)

async def get_users():
    """Get all user IDs efficiently"""
    try:
        target_db = db.get_db("users")
        collection = target_db["users_db"]
        # Use distinct for faster retrieval of just the user IDs
        return await collection.distinct("user")
    except Exception as e:
        logger.error(f"Error in get_users: {e}")
        return []

async def get_user(user_id):
    """Check if user exists efficiently"""
    try:
        target_db = db.get_db("users")
        collection = target_db["users_db"]
        user = await collection.find_one({"user": user_id})
        return user is not None
    except Exception as e:
        logger.error(f"Error in get_user: {e}")
        return False
    
async def add_user(user_id):
    """Add a new user efficiently"""
    try:
        target_db = db.get_db("users")
        collection = target_db["users_db"]
        await collection.update_one(
            {"user": user_id},
            {"$set": {"user": user_id}},
            upsert=True
        )
    except Exception as e:
        logger.error(f"Error in add_user: {e}")

async def del_user(user_id):
    """Delete a user efficiently"""
    try:
        target_db = db.get_db("users")
        collection = target_db["users_db"]
        await collection.delete_one({"user": user_id})
    except Exception as e:
        logger.error(f"Error in del_user: {e}")
