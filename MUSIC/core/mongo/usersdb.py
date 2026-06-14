import config
from .base_db import db

# Use the centralized db singleton but point to the legacy collection name
# to maintain backward compatibility with existing data
users_db = db.get_db("users").users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all users (legacy) - optimized with native MongoDB query"""
  user_list = []
  # Support both 'user' (legacy) and 'user_id' (new) keys in the collection
  async for user_doc in users_db.users.find({"$or": [{"user": {"$gt": 0}}, {"user_id": {"$gt": 0}}]}):
    user_list.append(user_doc.get('user') or user_doc.get('user_id'))
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists - optimized with find_one (O(1))"""
  user_doc = await users_db.users.find_one({"$or": [{"user": user}, {"user_id": user}]})
  return user_doc is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists - optimized with update_one + upsert"""
  await users_db.users.update_one(
    {"$or": [{"user": user}, {"user_id": user}]},
    {"$set": {"user": user, "user_id": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user - optimized with delete_one"""
  await users_db.users.delete_one({"$or": [{"user": user}, {"user_id": user}]})




