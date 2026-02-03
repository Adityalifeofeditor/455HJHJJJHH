from .base_db import db
import config

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs (Optimized using distinct)"""
  collection = db.get_collection("users")
  return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists (Optimized using find_one)"""
  collection = db.get_collection("users")
  return bool(await collection.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add a new user (Optimized using upsert)"""
  collection = db.get_collection("users")
  await collection.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete a user (Optimized)"""
  collection = db.get_collection("users")
  await collection.delete_one({"user": user})
