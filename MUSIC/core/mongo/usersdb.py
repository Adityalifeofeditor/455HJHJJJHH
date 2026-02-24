from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Optimization: Use distinct() instead of fetching all documents
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimization: Use find_one() for O(1) existence check instead of O(N) list check
  res = await db.users.find_one({"user": user})
  return res is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimization: Use update_one with upsert=True to avoid redundant get_users() call
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimization: Direct delete_one instead of fetching all users first
  await db.users.delete_one({"user": user})
