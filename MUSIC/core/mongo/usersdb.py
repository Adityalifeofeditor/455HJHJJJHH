from .base_db import db as shared_db

def get_collection():
  """Lazy collection getter to prevent NoneType errors at import time"""
  # Targeting the 'users' collection in the 'users' database for legacy compatibility
  return shared_db.get_collection("users", db_name="users")

# ----------------------------------------------------------- #

async def get_users():
  """Retrieve all user IDs efficiently using distinct"""
  if not await shared_db.is_connected():
    return []
  # The legacy collection structure uses {"user": user_id}
  return await get_collection().distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists using optimized find_one (O(1))"""
  if not await shared_db.is_connected():
    return False
  found = await get_collection().find_one({"user": user})
  return bool(found)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user using atomic update with upsert (O(1))"""
  if not await shared_db.is_connected():
    return
  await get_collection().update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user using native delete (O(1))"""
  if not await shared_db.is_connected():
    return
  await get_collection().delete_one({"user": user})
