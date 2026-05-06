from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Optimized: Use distinct to fetch only the 'user' field values directly from MongoDB
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimized: Use find_one for O(1) existence check instead of fetching the whole list
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimized: Use update_one with upsert=True for an atomic add-if-not-exists operation
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimized: Directly delete the user without checking existence first in-memory
  await db.users.delete_one({"user": user})
