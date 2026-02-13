from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs (Optimized)"""
    collection = db.get_collection("users")
    return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
    """Check if user exists (Optimized)"""
    collection = db.get_collection("users")
    return await collection.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Add user (Optimized)"""
    collection = db.get_collection("users")
    await collection.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Delete user (Optimized)"""
    collection = db.get_collection("users")
    await collection.delete_one({"user": user})
