from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs (Optimized)"""
  return await db.users.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  """Check user existence (O(1) Optimized)"""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user atomically (Optimized)"""
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user atomically (Optimized)"""
  await db.users.delete_one({"user": user})




