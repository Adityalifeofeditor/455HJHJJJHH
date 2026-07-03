from .base_db import db

# Optimized UserDB with native MongoDB operations
# O(1) find_one for existence checks, native upsert, and distinct for batch operations

async def get_users():
    """Get all user IDs using native distinct operator (High Performance)"""
    collection = db.get_collection("users_db")
    return await collection.distinct("user")

async def get_user(user):
    """Check user existence using O(1) find_one"""
    collection = db.get_collection("users_db")
    return await collection.find_one({"user": user}) is not None
    
async def add_user(user):
    """Add user using native upsert to prevent duplicates and race conditions"""
    collection = db.get_collection("users_db")
    await collection.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

async def del_user(user):
    """Delete user directly using native delete_one"""
    collection = db.get_collection("users_db")
    await collection.delete_one({"user": user})
