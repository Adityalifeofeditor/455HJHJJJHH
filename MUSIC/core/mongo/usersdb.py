from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
users_col = db.users


# ----------------------------------------------------------- #

async def get_users():
  """Get all users (Optimized using server-side distinct)"""
  return await users_col.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists (Optimized to O(1) using find_one)"""
  res = await users_col.find_one({"user": user})
  return True if res else False
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add new user (Optimized to O(1) using update_one with upsert)"""
  await users_col.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user (Optimized to O(1) using delete_one)"""
  await users_col.delete_one({"user": user})
