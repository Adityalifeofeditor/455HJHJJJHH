from .base_db import db

# Use the centralized connection pool
# Note: target the 'users' database and 'users_db' collection to match existing structure
users_db = db.get_collection("users_db", db_name="users")

# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs"""
    # Optimization: Use distinct() for faster retrieval of user IDs
    # Algorithm impact: O(N) -> O(log N) if indexed, or efficient native scan
    return await users_db.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user_id):
    """Check if user exists"""
    # Optimization: Use find_one() for O(1) existence check
    # Algorithm impact: O(N) application-side scan -> O(1) database lookup
    user = await users_db.find_one({"user": user_id})
    return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id):
    """Add new user"""
    # Optimization: Use update_one with upsert=True to avoid redundant checks
    # Impact: Reduces round-trips from 2 to 1 and avoids O(N) list fetch
    await users_db.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id):
    """Delete user"""
    # Optimization: Direct deletion instead of fetching full list first
    # Impact: O(N) application-side fetch -> O(1) targeted deletion
    await users_db.delete_one({"user": user_id})
