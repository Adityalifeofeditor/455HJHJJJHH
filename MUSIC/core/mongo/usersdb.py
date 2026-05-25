from .base_db import db

# Using 'users_db' collection within the main database
users_db = db.get_collection("users_db")


# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs (O(N) but optimized with projection)"""
    # Performance win: Fetch only the 'user' field to minimize data transfer from DB to App
    cursor = users_db.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0})
    return [user['user'] async for user in cursor]

# ----------------------------------------------------------- #

async def get_user(user):
    """Check if user exists (O(1))"""
    # Performance win: find_one is O(1) compared to checking an in-memory list (O(N))
    result = await users_db.find_one({"user": user}, {"user": 1})
    return result is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Add user if not exists (O(1))"""
    # Performance win: Atomic update_one with upsert=True eliminates the need for separate existance check
    await users_db.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Delete user (O(1))"""
    # Performance win: direct deletion
    await users_db.delete_one({"user": user})
