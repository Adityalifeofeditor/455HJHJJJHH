from .base_db import db

# Legacy collection handler for compatibility
# Original logic interpretation for legacy consistency:
# mongo = MongoCli(MONGO_DB)
# db = mongo.users (targets 'users' database)
# db = db.users_db (targets 'users_db' collection in 'users' database)
# async for user in db.users.find(...) (targets 'users' collection in 'users_db' database? No, likely 'users' database, 'users_db' collection)
# In Motor, if db is mongo.users, db.users_db is a collection.
# db.users_db.users would be collection 'users' in database 'users_db'.

# ----------------------------------------------------------- #

async def get_users():
    """Optimized: Use distinct for memory efficiency"""
    # Targeting 'users_db.users' collection in 'users' database for legacy consistency
    # (Resolved from mongo.users.users_db.users mapping in original code)
    collection = db.get_collection("users_db.users", db_name="users")
    return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
    """Optimized: O(1) existence check using find_one"""
    collection = db.get_collection("users_db.users", db_name="users")
    return await collection.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Optimized: Atomic upsert to avoid redundant check"""
    collection = db.get_collection("users_db.users", db_name="users")
    await collection.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Optimized: Direct deletion"""
    collection = db.get_collection("users_db.users", db_name="users")
    await collection.delete_one({"user": user})




