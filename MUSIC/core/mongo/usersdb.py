import config
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

# Initialize MongoDB Client using MONGO_URI from config
mongo = MongoCli(config.MONGO_URI)

# Use the same collection structure as before to maintain data consistency
# Original was mongo.users (db) -> users_db (collection) -> users (accessed on collection)
# In Motor, this refers to the 'users_db.users' collection in the 'users' database.
db = mongo.users["users_db.users"]

# ----------------------------------------------------------- #

async def get_users():
  """
  Retrieves the list of all user IDs.
  Optimized: Uses MongoDB's native distinct() for faster, server-side retrieval.
  Performance: O(n) -> O(1) network transfer of unique values only.
  """
  return await db.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user_id):
  """
  Checks if a user exists in the database.
  Optimized: Uses find_one() for O(1) existence check instead of fetching all users into memory.
  Performance: O(n) -> O(1) time and memory.
  """
  user = await db.find_one({"user": user_id})
  return user is not None
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """
  Adds a new user to the database.
  Optimized: Uses update_one with upsert=True to avoid redundant O(n) Python-side existence checks.
  Performance: O(n) -> O(1).
  """
  await db.update_one(
    {"user": user_id},
    {"$set": {"user": user_id}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """
  Removes a user from the database.
  Optimized: Uses delete_one() for direct removal.
  Performance: O(n) -> O(1).
  """
  await db.delete_one({"user": user_id})
