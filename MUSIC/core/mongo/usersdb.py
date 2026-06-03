from .base_db import db

# Using the centralized db singleton to ensure connection pooling consistency.
# Legacy collection was 'users' in 'users' database, but we use the 'users' collection
# in the main database for better organization while maintaining the same field structure.

async def get_users():
    """Optimized: Use distinct() for server-side extraction of user IDs"""
    collection = db.get_collection("users")
    return await collection.distinct("user", {"user": {"$gt": 0}})

async def get_user(user):
    """Optimized: Use find_one for O(1) check"""
    collection = db.get_collection("users")
    user_doc = await collection.find_one({"user": user})
    return bool(user_doc)
    
async def add_user(user):
    """Optimized: Use update_one with upsert=True for atomic add"""
    collection = db.get_collection("users")
    await collection.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

async def del_user(user):
    """Optimized: Direct deletion"""
    collection = db.get_collection("users")
    await collection.delete_one({"user": user})
