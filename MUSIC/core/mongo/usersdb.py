from config import MONGO_URI as MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get list of valid user IDs (optimized with distinct)"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists (optimized with find_one)"""
  res = await db.users.find_one({"user": user})
  return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists (optimized with atomic update_one)"""
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user (optimized with delete_one)"""
  await db.users.delete_one({"user": user})
