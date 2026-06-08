from .base_db import db
import logging

logger = logging.getLogger(__name__)

# Standard collection for users across the project
# Standardizing on 'users_db' collection
users_col = db.get_collection("users_db")

# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs - O(N) operation, use sparingly"""
    try:
        user_list = []
        # Finding all where either 'user' or 'user_id' exists and is > 0
        async for user in users_col.find({"$or": [{"user": {"$gt": 0}}, {"user_id": {"$gt": 0}}]}, {"user": 1, "user_id": 1}):
            uid = user.get('user') or user.get('user_id')
            if uid:
                user_list.append(uid)
        return user_list
    except Exception as e:
        logger.error(f"Error in get_users: {e}")
        return []

# ----------------------------------------------------------- #

async def get_user(user_id: int):
    """Check if user exists - O(1) performance"""
    try:
        # Search in BOTH 'user' (legacy) and 'user_id' (new UserDB) fields for compatibility
        user = await users_col.find_one({"$or": [{"user": user_id}, {"user_id": user_id}]}, {"_id": 1})
        return user is not None
    except Exception as e:
        logger.error(f"Error in get_user: {e}")
        return False
    
# ----------------------------------------------------------- #

async def add_user(user_id: int):
    """Add user if not exists - O(1) performance"""
    try:
        # Use user field for backward compatibility here
        await users_col.update_one(
            {"user": user_id},
            {"$set": {"user": user_id}},
            upsert=True
        )
    except Exception as e:
        logger.error(f"Error in add_user: {e}")

# ----------------------------------------------------------- #

async def del_user(user_id: int):
    """Delete user - O(1) performance"""
    try:
        await users_col.delete_one({"$or": [{"user": user_id}, {"user_id": user_id}]})
    except Exception as e:
        logger.error(f"Error in del_user: {e}")
