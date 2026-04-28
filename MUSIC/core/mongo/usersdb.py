from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
# Legacy database mapping: mongo.users.users_db.users
# Effectively using 'users' database and 'users' collection via users_db alias
db = mongo.users
db.users_db = db


# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Use distinct to get user IDs directly from MongoDB"""
  return await db.users_db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: O(1) existence check using find_one"""
  return bool(await db.users_db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: Atomic update with upsert to prevent duplicates efficiently"""
  await db.users_db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: Direct deletion without pre-fetching the whole list"""
  await db.users_db.users.delete_one({"user": user})
