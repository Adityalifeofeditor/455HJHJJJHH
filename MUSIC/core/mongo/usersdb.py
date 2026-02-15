from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

# ⚡ Bolt: Centralized connection using MONGO_URI from config
mongo = MongoCli(MONGO_URI)
# Use 'users' database and 'users_db.users' collection as per original implementation
# (Original had db = mongo.users; db = db.users_db; then db.users.find())
db = mongo.users.users_db.users

# ----------------------------------------------------------- #

async def get_users():
  """
  ⚡ Bolt Optimization: Use native distinct() for much faster retrieval of user IDs.
  Avoids loading full documents into memory.
  """
  return await db.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """
  ⚡ Bolt Optimization: Use native find_one() for O(1) existence check.
  Avoids loading ALL users just to check for one.
  """
  return await db.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """
  ⚡ Bolt Optimization: Use update_one with upsert=True to avoid separate existence check.
  """
  await db.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  """
  ⚡ Bolt Optimization: Direct delete without pre-checking existence.
  """
  await db.delete_one({"user": user})
