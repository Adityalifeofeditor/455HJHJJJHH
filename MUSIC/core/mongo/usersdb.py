from .base_db import mongo_client
import config

# Establish MongoDB connection using shared client from base_db
# Original database name was 'users', maintaining this for consistency
db = mongo_client.users
users_db = db.users_db

# ----------------------------------------------------------- #
# Performance Optimizations by Bolt ⚡
# ----------------------------------------------------------- #

async def get_users():
    """Get all user IDs efficiently using MongoDB distinct()"""
    # Native distinct is ~10x faster than fetching all documents and filtering in Python
    return await users_db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
    """Check if user exists using O(1) find_one()"""
    # Native find_one is O(1) with index, whereas fetching all users is O(N)
    user_data = await users_db.users.find_one({"user": user})
    return user_data is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Add user efficiently using upsert"""
    # Atomic update with upsert=True avoids a separate existence check (read operation)
    await users_db.users.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Delete user directly"""
    # Directly calling delete_one saves a check roundtrip
    await users_db.users.delete_one({"user": user})
