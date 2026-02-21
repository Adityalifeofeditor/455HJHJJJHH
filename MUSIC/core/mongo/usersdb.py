from .base_db import db as base_db

# Reuse the central connection pool for legacy user database
# Path: mongo.users.users_db.users
db = base_db.client.users.users_db


# ----------------------------------------------------------- #

async def get_users():
    """Get list of all user IDs - Optimized with distinct()"""
    return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
    """Check if user exists - Optimized with find_one() [O(1)]"""
    return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Add new user - Optimized with upsert to avoid redundant check"""
    await db.users.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Delete user - Optimized by removing existence check"""
    await db.users.delete_one({"user": user})
