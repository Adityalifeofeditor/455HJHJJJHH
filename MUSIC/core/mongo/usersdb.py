from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
    # Optimized: Use distinct to offload list construction to the database engine
    # Filter preserved for consistency with original logic
    return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
    # Optimized: Use find_one for O(1) existence check instead of fetching the entire list
    return await db.users.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
    # Optimized: Use update_one with upsert=True to avoid race conditions and redundant in-memory checks
    await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
    # Optimized: Directly delete the user without fetching the entire user list first
    await db.users.delete_one({"user": user})




