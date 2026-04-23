from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Retrieve list of user IDs efficiently using native distinct."""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """O(1) existence check using find_one."""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Atomic addition with upsert to avoid redundant full-list fetch."""
  await db.users.update_one(
      {"user": user},
      {"$setOnInsert": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Direct deletion without pre-checking existence in memory."""
  await db.users.delete_one({"user": user})




