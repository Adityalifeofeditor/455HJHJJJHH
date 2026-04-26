from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

mongo = MongoCli(MONGO_DB)
# Targeting the specific collection used in legacy code
# mongo.users -> database "users"
# .users_db -> collection "users_db" (or part of the path)
# .users -> collection "users"
# Resulting in mongo['users']['users_db.users']
users_col = mongo.users.users_db.users

# ----------------------------------------------------------- #

async def get_users():
  """
  Optimized: Uses MongoDB native distinct() to fetch unique user IDs.
  Offloads filtering and uniqueness to the database engine.
  """
  return await users_col.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """
  Optimized: Uses O(1) find_one() instead of O(N) in-memory list check.
  """
  return bool(await users_col.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """
  Optimized: Uses atomic update_one with upsert=True.
  Eliminates the need for a separate 'if exists' check.
  """
  await users_col.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """
  Optimized: Directly deletes the user without pre-checking existence.
  """
  await users_col.delete_one({"user": user})
