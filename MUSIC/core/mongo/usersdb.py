from .base_db import db
import config

# Use the centralized db singleton for connection pooling
# The legacy code was using 'users' database and 'users_db' collection
collection = db.get_collection("users_db", db_name="users")

# ----------------------------------------------------------- #

async def get_users():
  """Legacy method to get all user IDs. Optimized to use distinct for better performance."""
  if not await db.is_connected():
    return []

  # Using distinct() is more efficient than fetching all documents and extracting IDs in memory
  # It also handles the non-uniform 'user' vs 'user_id' keys if needed,
  # but legacy code strictly used 'user'.
  return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Legacy check for user existence. Optimized to O(1) with find_one."""
  if not await db.is_connected():
    return False
    
  # O(1) existence check instead of O(N) in-memory check
  # We check both 'user' and 'user_id' to handle non-uniform schema
  res = await collection.find_one({"$or": [{"user": user}, {"user_id": user}]})
  return bool(res)

# ----------------------------------------------------------- #

async def add_user(user):
  """Legacy method to add user. Optimized to O(1) with upsert."""
  if not await db.is_connected():
    return

  # Using update_one with upsert=True prevents race conditions and is O(1)
  await collection.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Legacy method to delete user. Optimized to O(1)."""
  if not await db.is_connected():
    return

  # O(1) deletion instead of fetching all users first
  await collection.delete_one({"user": user})
