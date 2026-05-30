from .base_db import db

# The original code:
# mongo = MongoCli(MONGO_DB)
# db = mongo.users
# db = db.users_db
# This actually meant database 'users' and collection 'users_db' OR
# database 'users' and collection 'users'?
# Let's check original usersdb.py again.
# Original:
# mongo = MongoCli(MONGO_DB)
# db = mongo.users
# db = db.users_db
# In motor: mongo.users is a Database object. db.users_db is a Collection object.
# So collection name is 'users_db'.

users_db = db.get_collection("users_db")

# ----------------------------------------------------------- #

async def get_users():
    """Get all users (optimized with projection)"""
    user_list = []
    # Use projection to only fetch the "user" field, reducing data transfer
    async for user in users_db.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
        user_list.append(user['user'])
    return user_list

# ----------------------------------------------------------- #

async def get_user(user_id: int):
    """Check if user exists (O(1) native MongoDB operation)"""
    # Optimized from O(N) in-memory check to O(1) server-side check
    user = await users_db.find_one({"user": user_id}, {"_id": 1})
    return user is not None
    
# ----------------------------------------------------------- #

async def add_user(user_id: int):
    """Add user (optimized with upsert)"""
    # Use update_one with upsert=True to add user only if they don't exist
    # This is an atomic operation and avoids the race condition of check-then-insert
    await users_db.update_one(
        {"user": user_id},
        {"$set": {"user": user_id}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user_id: int):
    """Delete user (native MongoDB operation)"""
    # Optimized to direct deletion without fetching all users
    await users_db.delete_one({"user": user_id})
