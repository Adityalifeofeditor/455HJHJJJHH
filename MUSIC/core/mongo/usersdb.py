from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
    """Get list of all user IDs using distinct (Optimized)"""
    if not await db.is_connected():
        return []
    collection = db.get_collection("users_db", "users")
    return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user_id):
    """Check if user exists using find_one (Optimized)"""
    if not await db.is_connected():
        return False
    collection = db.get_collection("users_db", "users")
    user = await collection.find_one({"user": user_id})
    return user is not None
    
# ----------------------------------------------------------- #

async def add_user(user_id):
    """Add user using update_one with upsert (Optimized)"""
    if not await db.is_connected():
        return
    collection = db.get_collection("users_db", "users")
    await collection.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id):
    """Delete user using delete_one (Optimized)"""
    if not await db.is_connected():
        return
    collection = db.get_collection("users_db", "users")
    await collection.delete_one({"user": user_id})
