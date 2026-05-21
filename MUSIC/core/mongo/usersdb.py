from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs (optimized with projection)"""
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists (O(1) server-side)"""
  found = await db.users.find_one({"user": user})
  return bool(found)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists (Atomic upsert)"""
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user"""
  await db.users.delete_one({"user": user})
