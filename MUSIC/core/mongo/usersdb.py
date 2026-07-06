from .base_db import db

# Use the centralized users collection (supporting legacy names)
users_collection = db.get_db("users").users

# ----------------------------------------------------------- #

async def get_users():
  """Get list of user IDs (Optimized)"""
  if not await db.is_connected():
    return []
  # Support both 'user' and 'user_id' fields for backward compatibility
  users = await users_collection.distinct("user")
  if not users:
      users = await users_collection.distinct("user_id")
  return users

# ----------------------------------------------------------- #

async def get_user(user_id):
  """Check if user exists (O(1) search)"""
  if not await db.is_connected():
    return False
  # Search by both possible field names
  user = await users_collection.find_one({"$or": [{"user": user_id}, {"user_id": user_id}]})
  return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """Add user to database (Optimized with upsert)"""
  if not await db.is_connected():
    return
  await users_collection.update_one(
      {"user": user_id},
      {"$set": {"user": user_id}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """Delete user from database"""
  if not await db.is_connected():
    return
  await users_collection.delete_one({"$or": [{"user": user_id}, {"user_id": user_id}]})
