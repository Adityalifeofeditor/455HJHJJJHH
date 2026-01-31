from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Bolt ⚡: Optimized using distinct() to fetch only user IDs directly.
  Much faster than fetching full documents and building a list in Python.
  """
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Bolt ⚡: Optimized using find_one() for O(1) existence check.
  Replaces inefficient O(N) Python-side search.
  """
  user_data = await db.users.find_one({"user": user})
  return user_data is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Bolt ⚡: Optimized using update_one with upsert=True.
  Avoids redundant lookups and ensures atomic addition.
  """
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Bolt ⚡: Optimized using direct delete_one."""
  await db.users.delete_one({"user": user})
