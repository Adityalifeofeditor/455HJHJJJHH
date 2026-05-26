from .base_db import db

# Use the 'users_db' collection within the centralized database
users_collection = db.get_collection("users_db")

# ----------------------------------------------------------- #

async def get_users():
    """
    Returns a list of all user IDs.
    Optimized with a projection to only fetch the 'user' field.
    """
    user_list = []
    # Optimization: Use projection to reduce network traffic
    async for user in users_collection.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
        user_list.append(user['user'])
    return user_list

# ----------------------------------------------------------- #

async def get_user(user_id):
    """
    Checks if a user exists in the database.
    Optimized: O(1) lookup using find_one instead of fetching all users.
    """
    user = await users_collection.find_one({"user": user_id})
    return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id):
    """
    Adds a user to the database.
    Optimized: Uses update_one with upsert=True to avoid manual existence check.
    """
    await users_collection.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id):
    """
    Removes a user from the database.
    Optimized: Direct delete_one instead of fetching all users first.
    """
    await users_collection.delete_one({"user": user_id})
