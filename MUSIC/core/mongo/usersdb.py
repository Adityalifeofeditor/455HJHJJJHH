from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs"""
  collection = db.get_collection("users_db")
  return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists"""
  collection = db.get_collection("users_db")
  res = await collection.find_one({"$or": [{"user": user}, {"user_id": user}]})
  return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add new user"""
  collection = db.get_collection("users_db")
  await collection.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user"""
  collection = db.get_collection("users_db")
  await collection.delete_one({"$or": [{"user": user}, {"user_id": user}]})
