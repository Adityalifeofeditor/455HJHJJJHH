from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Use distinct to get all user IDs in O(1) database time"""
  if not await db.is_connected():
      return []

  collection = db.users
  # Native MongoDB distinct is much faster than fetching all docs
  return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: Use O(1) find_one instead of loading all users into memory"""
  if not await db.is_connected():
      return False

  collection = db.users
  # Use native find_one with projection to check existence
  found = await collection.find_one({"user": user}, {"_id": 1})
  return found is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: Use update_one with upsert=True to avoid race conditions and redundant checks"""
  if not await db.is_connected():
      return

  collection = db.users
  await collection.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: Use native delete_one"""
  if not await db.is_connected():
      return

  collection = db.users
  await collection.delete_one({"user": user})
