from .base_db import db

# ----------------------------------------------------------- #
# Optimized user database operations
# Using native MongoDB operations for better performance
# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs using distinct for O(N) performance on DB side"""
    collection = db.get_collection("users")
    # Using distinct is much faster than fetching all documents
    return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user_id: int):
    """Check if user exists using find_one for O(1) performance"""
    collection = db.get_collection("users")
    # find_one is O(1) compared to O(N) searching in a list
    user = await collection.find_one({"user": user_id})
    return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id: int):
    """Add user using update_one with upsert=True for atomicity and speed"""
    collection = db.get_collection("users")
    # update_one with upsert=True replaces existence check + insert
    await collection.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id: int):
    """Delete user from database"""
    collection = db.get_collection("users")
    await collection.delete_one({"user": user_id})
