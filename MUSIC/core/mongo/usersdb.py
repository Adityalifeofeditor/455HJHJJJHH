from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs - Optimized with projection"""
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists - Optimized to O(1) using find_one"""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user - Optimized to atomic update with upsert"""
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user - Optimized by removing redundant existence check"""
  await db.users.delete_one({"user": user})
