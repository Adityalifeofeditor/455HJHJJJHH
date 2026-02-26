import config
from .base_db import db

# Use the specific collection structure: Database 'users' -> Collection 'users_db' -> Attribute 'users'
users_db = db.get_collection("users_db", db_name="users").users

# ----------------------------------------------------------- #

async def get_users():
  """Get list of all user IDs - Optimized with distinct() ⚡"""
  return await users_db.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists - Optimized with find_one() ⚡"""
  res = await users_db.find_one({"user": user})
  return True if res else False
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists - Optimized with upsert ⚡"""
  await users_db.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user"""
  await users_db.delete_one({"user": user})
