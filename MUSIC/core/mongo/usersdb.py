from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Optimized: Use distinct for O(1) field retrieval instead of fetching full documents
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimized: Use find_one for O(1) existence check instead of fetching all users
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimized: Use atomic update_one with upsert=True to avoid pre-fetching the list
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimized: Direct deletion without existence check (safe if user doesn't exist)
  await db.users.delete_one({"user": user})




