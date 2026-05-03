from config import MONGO_URI as MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
users_db = mongo.users
db = users_db.users_db # Legacy mapping: db.users will refer to the 'users_db.users' collection


# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Get all user IDs using distinct"""
  # Bolt: Using distinct on the 'users' collection within 'users_db' namespace
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: O(1) existence check using find_one"""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: Atomic update with upsert to eliminate in-memory check"""
  await db.users.update_one(
      {"user": user},
      {"$setOnInsert": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: Direct delete without pre-check"""
  await db.users.delete_one({"user": user})
