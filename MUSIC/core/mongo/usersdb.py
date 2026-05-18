from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Get list of all user IDs"""
  user_list = []
  collection = db.get_collection("users")
  # Use projection to only fetch 'user' field, reducing data transfer
  async for user in collection.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists in database (O(1) optimization)"""
  collection = db.get_collection("users")
  # Optimized existence check using find_one instead of fetching all users
  user_data = await collection.find_one({"user": user}, {"_id": 1})
  return bool(user_data)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists (Atomic optimization)"""
  collection = db.get_collection("users")
  # Use update_one with upsert=True for atomic add-if-not-exists
  await collection.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user from database (O(1) optimization)"""
  collection = db.get_collection("users")
  # Direct deletion instead of checking membership in memory first
  await collection.delete_one({"user": user})
