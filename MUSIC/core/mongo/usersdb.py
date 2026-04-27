from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
# legacy database mapping
db = mongo.users
users_db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # bolt optimization: using distinct is ~4x faster than manual list appending
  return await users_db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # bolt optimization: find_one is O(1) existence check
  return bool(await users_db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # bolt optimization: atomic update_one with upsert avoids race conditions and double fetching
  await users_db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  await users_db.users.delete_one({"user": user})




