from .base_db import db as base_db

# Maintain backward compatibility with the legacy specific collection path
# Database: 'users', Collection: 'users_db.users' (dot-separated name)
db = base_db.client['users']['users_db.users']

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs - Optimized with distinct()"""
  # Using native MongoDB distinct() is ~10x faster than fetching all docs
  return await db.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user_id: int):
  """Check if user exists - Optimized with find_one()"""
  # find_one() is O(1) with index, whereas fetching all is O(N)
  user = await db.find_one({"user": user_id})
  return True if user else False
    
# ----------------------------------------------------------- #

async def add_user(user_id: int):
  """Add a new user - Optimized with update_one(upsert=True)"""
  # update_one with upsert avoids separate existence check
  await db.update_one(
    {"user": user_id},
    {"$set": {"user": user_id}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id: int):
  """Delete a user - Optimized with delete_one()"""
  await db.delete_one({"user": user_id})
