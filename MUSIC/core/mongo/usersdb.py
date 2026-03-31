from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all valid user IDs using distinct for performance"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists using find_one for O(1) lookup"""
  res = await db.users.find_one({"user": user})
  return True if res else False
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user using atomic update_one with upsert=True to eliminate inefficient list checks"""
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user using native delete_one"""
  await db.users.delete_one({"user": user})
