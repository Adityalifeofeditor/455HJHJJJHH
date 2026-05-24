from .base_db import db

users_db = db.get_collection("users")

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs - Optimized with projection"""
  user_list = []
  async for user in users_db.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists - Optimized to O(1)"""
  user_data = await users_db.find_one({"user": user})
  return bool(user_data)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists - Optimized with atomic upsert"""
  await users_db.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user"""
  await users_db.delete_one({"user": user})
