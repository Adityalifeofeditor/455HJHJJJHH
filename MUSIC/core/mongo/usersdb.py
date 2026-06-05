from .base_db import db

# Use the centralized collection
# Legacy usersdb used "users" database and "users" collection
# But Database singleton uses DB_NAME ("audio_bot") and "users" collection
# Let's check what it was before
users_col = db.get_collection("users")

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs (Optimized)"""
  # Support both legacy 'user' and new 'user_id'
  user_ids = await users_col.distinct("user_id")
  legacy_ids = await users_col.distinct("user")
  return list(set(user_ids + legacy_ids))

# ----------------------------------------------------------- #

async def get_user(user_id):
  """Check if user exists (O(1) Optimized)"""
  user = await users_col.find_one(
      {"$or": [{"user_id": user_id}, {"user": user_id}]},
      projection={"_id": 1}
  )
  return user is not None
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """Add user if not exists (O(1) Optimized)"""
  await users_col.update_one(
      {"$or": [{"user_id": user_id}, {"user": user_id}]},
      {"$setOnInsert": {"user_id": user_id, "user": user_id, "is_premium": False, "is_banned": False}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """Delete user (O(1) Optimized)"""
  await users_col.delete_one({"$or": [{"user_id": user_id}, {"user": user_id}]})
