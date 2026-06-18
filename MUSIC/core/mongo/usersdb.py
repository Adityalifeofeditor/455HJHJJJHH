from .base_db import db

# Legacy usersdb.py refactored for performance
# Using native MongoDB operations instead of in-memory O(N) checks

async def get_users():
    """Get all user IDs - Optimized using distinct"""
    if not await db.is_connected():
        return []
    collection = db.get_collection("users_db")
    return await collection.distinct("user")

async def get_user(user_id):
    """Check if user exists - Optimized O(1)"""
    if not await db.is_connected():
        return False
    collection = db.get_collection("users_db")
    user = await collection.find_one({"user": user_id})
    return user is not None

async def add_user(user_id):
    """Add user - Optimized with upsert"""
    if not await db.is_connected():
        return
    collection = db.get_collection("users_db")
    await collection.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

async def del_user(user_id):
    """Delete user - Optimized"""
    if not await db.is_connected():
        return
    collection = db.get_collection("users_db")
    await collection.delete_one({"user": user_id})
