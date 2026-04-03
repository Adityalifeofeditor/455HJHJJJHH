from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Optimized: Use distinct to get user IDs directly from MongoDB
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimized: Use find_one for O(1) existence check instead of fetching all users
  return await db.users.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimized: Use atomic update_one with upsert=True to avoid redundant check-and-insert
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimized: Direct delete_one call
  await db.users.delete_one({"user": user})
