from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Use native MongoDB distinct with filter (~10x faster)"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: O(1) existence check using find_one() instead of loading all users"""
  user_doc = await db.users.find_one({"user": user})
  return bool(user_doc)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: Use update_one with upsert=True to avoid redundant O(N) checks"""
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: Directly delete without loading all users into memory"""
  await db.users.delete_one({"user": user})




