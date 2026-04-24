from config import MONGO_URI as MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Use distinct to get user IDs only"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: O(1) existence check"""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: Atomic update with upsert"""
  await db.users.update_one(
      {"user": user},
      {"$setOnInsert": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: Direct delete"""
  await db.users.delete_one({"user": user})
