from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs efficiently using distinct"""
  collection = db.get_collection("users")
  return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user_id):
  """Check if user exists using O(1) find_one"""
  collection = db.get_collection("users")
  user = await collection.find_one({"user": user_id}, projection={"_id": 1})
  return user is not None
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """Add user using atomic update_one with upsert"""
  collection = db.get_collection("users")
  await collection.update_one(
      {"user": user_id},
      {"$set": {"user": user_id}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """Delete user using O(1) delete_one"""
  collection = db.get_collection("users")
  await collection.delete_one({"user": user_id})
