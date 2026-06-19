from .base_db import db

# Target collection: 'users' database, 'users' collection
# Note: db.get_db("users") returns the 'users' database
# then we get the 'users' collection from it.
collection = db.get_db("users").users

# ----------------------------------------------------------- #

async def get_users():
  """Get list of user IDs (O(N) data transfer, use with caution)"""
  # Optimized: Using distinct on 'user' field is faster than fetching full documents
  return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user_id):
  """Check user existence (O(1) server-side)"""
  # Optimized: find_one is O(1), much faster than 'user_id in await get_users()'
  user = await collection.find_one({"user": user_id})
  return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """Add user if not exists (O(1) server-side)"""
  # Optimized: update_one with upsert handles existence check atomically
  await collection.update_one(
      {"user": user_id},
      {"$set": {"user": user_id}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """Delete user (O(1) server-side)"""
  # Optimized: delete_one is O(1)
  await collection.delete_one({"user": user_id})
