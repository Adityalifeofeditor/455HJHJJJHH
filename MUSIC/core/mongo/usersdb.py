from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """
  Optimized: Uses MongoDB's native distinct() to fetch all user IDs.
  Performance: O(1) database call instead of iterating through all documents.
  """
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """
  Optimized: Uses find_one() for O(1) existence check.
  Performance: Avoids loading the entire user list into memory.
  """
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """
  Optimized: Uses update_one() with upsert=True for atomic insertion.
  Performance: Removes redundant existence check before insertion.
  """
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  """
  Optimized: Directly calls delete_one().
  Performance: Removes redundant existence check before deletion.
  """
  await db.users.delete_one({"user": user})
