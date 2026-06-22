from .base_db import db

# Optimized Legacy UsersDB
# Uses centralized db singleton for connection pooling
# Optimized to O(1) existence checks and server-side updates

# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs (Optimized using distinct)"""
    if not await db.is_connected():
        return []
    # Use distinct to get only user IDs, much faster than fetching full documents
    return await db.get_db("users").users_db.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
    """Check if user exists (Optimized to O(1))"""
    if not await db.is_connected():
        return False
    # find_one is O(1) with index, much faster than fetching all and checking in memory
    res = await db.get_db("users").users_db.find_one({"user": user})
    return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Add user (Optimized with upsert)"""
    if not await db.is_connected():
        return
    # Use update_one with upsert=True to avoid race conditions and redundant checks
    await db.get_db("users").users_db.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Delete user (Optimized)"""
    if not await db.is_connected():
        return
    await db.get_db("users").users_db.delete_one({"user": user})
