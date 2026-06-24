from .base_db import db

# Use the centralized db singleton for connection pooling
# legacy modules used to create their own MongoCli, which is inefficient.

users_db = db.get_db("users").users_db

# ----------------------------------------------------------- #

async def get_users():
    """Fetch all user IDs from the database using projection for efficiency."""
    user_list = []
    async for user in users_db.find({"user": {"$gt": 0}}, {"user": 1}):
        user_list.append(user['user'])
    return user_list

# ----------------------------------------------------------- #

async def get_user(user_id: int):
    """Check if a user exists using O(1) find_one instead of fetching all users."""
    user = await users_db.find_one({"user": user_id}, {"_id": 1})
    return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id: int):
    """Add a user using update_one with upsert for atomicity and efficiency."""
    await users_db.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id: int):
    """Delete a user using native MongoDB delete_one."""
    await users_db.delete_one({"user": user_id})
