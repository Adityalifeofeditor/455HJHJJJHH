from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """
  Optimized using distinct to fetch unique user IDs directly from MongoDB.
  Expected performance gain: O(1) database operation, reduced data transfer.
  """
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """
  Optimized existence check using find_one.
  Expected performance gain: O(1) search, avoids fetching all users into memory.
  """
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """
  Optimized atomic addition using update_one with upsert.
  Expected performance gain: Single database trip, avoids O(N) in-memory check.
  """
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """
  Optimized deletion.
  Expected performance gain: Single database trip, no prior existence check needed.
  """
  await db.users.delete_one({"user": user})




