from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
users_db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all users - Optimized with distinct()"""
  return await users_db.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists - Optimized with find_one()"""
  res = await users_db.find_one({"user": user})
  return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists - Optimized with upsert"""
  await users_db.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user - Optimized with delete_one()"""
  await users_db.delete_one({"user": user})
