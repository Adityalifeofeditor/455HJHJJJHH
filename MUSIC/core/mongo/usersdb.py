from .base_db import db

# The legacy module used: mongo.users.users_db.users
# This maps to: Database 'users', Collection 'users' in the 'users_db' context.
# To maintain data consistency, we target the 'users' collection within the 'users' database.

# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Get all user IDs using distinct for better performance"""
  collection = db.get_collection("users", db_name="users")
  # Filter only valid users using legacy logic
  return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized: O(1) check for user existence using find_one"""
  collection = db.get_collection("users", db_name="users")
  user_data = await collection.find_one({"user": user})
  return bool(user_data)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Optimized: Atomic update with upsert=True to avoid race conditions"""
  collection = db.get_collection("users", db_name="users")
  await collection.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Optimized: Direct deletion without pre-fetching list"""
  collection = db.get_collection("users", db_name="users")
  await collection.delete_one({"user": user})
