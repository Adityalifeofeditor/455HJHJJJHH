from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Bolt: Using distinct() is significantly faster than iterating over a cursor
  # to fetch just the user IDs.
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Bolt: find_one() is O(1) for existence checks, much better than
  # fetching the entire list of users into memory.
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Bolt: update_one with upsert=True is an atomic way to ensure a user
  # exists without needing a separate existence check.
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # Bolt: delete_one can be called directly. MongoDB handles non-existent
  # documents gracefully, so we skip the redundant existence check.
  await db.users.delete_one({"user": user})




