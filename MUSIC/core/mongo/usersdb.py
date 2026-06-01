from .base_db import db

# Get the 'users_db' collection from the database
users_col = db.get_collection("users_db")

# ----------------------------------------------------------- #

async def get_users():
    """
    Optimized: Returns a list of all user IDs.
    Uses projection to minimize data transfer.
    """
    user_list = []
    # Using projection to only fetch the 'user' field
    async for user in users_col.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
        user_list.append(user['user'])
    return user_list

# ----------------------------------------------------------- #

async def get_user(user_id):
    """
    Optimized: Checks if a user exists in O(1) time.
    """
    user = await users_col.find_one({"user": user_id})
    return True if user else False
    
# ----------------------------------------------------------- #

async def add_user(user_id):
    """
    Optimized: Adds a user atomically using upsert.
    Eliminates redundant get_users() call.
    """
    await users_col.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id):
    """
    Optimized: Deletes a user directly.
    Eliminates redundant get_users() call.
    """
    await users_col.delete_one({"user": user_id})
