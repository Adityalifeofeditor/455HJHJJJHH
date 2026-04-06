from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Optimized using distinct for memory efficiency
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimized using find_one for O(1) time complexity
  found = await db.users.find_one({"user": user})
  return bool(found)
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimized using atomic update_one with upsert=True
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimized using direct delete_one
  await db.users.delete_one({"user": user})




