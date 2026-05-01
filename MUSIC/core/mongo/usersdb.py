from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Bolt: Optimized to use distinct for faster ID retrieval without fetching full documents
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Bolt: Optimized existence check to O(1) using find_one instead of fetching all users
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Bolt: Optimized to use update_one with upsert=True to avoid double query (get + insert)
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Bolt: Directly delete without checking existence first to save one RTT
  await db.users.delete_one({"user": user})
