from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Optimized: fetches only user IDs using distinct()"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: uses find_one() for O(1) existence check"""
  user_data = await db.users.find_one({"user": user})
  return bool(user_data)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: uses update_one with upsert=True to avoid redundant lookup"""
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: direct deletion without prior existence check"""
  await db.users.delete_one({"user": user})




