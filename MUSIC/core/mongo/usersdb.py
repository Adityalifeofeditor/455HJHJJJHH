from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

# Isolated connection for legacy users database structure
_mongo_client = MongoCli(MONGO_DB)
_users_db = _mongo_client.users
# Original code used the 'users' collection within the 'users_db' context
_collection = _users_db.users_db.users

# ----------------------------------------------------------- #

async def get_users():
  """Fetch all user IDs using native distinct() for performance."""
  return await _collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """O(1) existence check using find_one instead of loading all users."""
  return await _collection.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Atomic add using update_one with upsert=True."""
  await _collection.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Native delete operation."""
  await _collection.delete_one({"user": user})
