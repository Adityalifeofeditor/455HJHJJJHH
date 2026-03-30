from .base_db import db

# Use shared connection pool and target 'users' database / 'users' collection
collection = db.get_collection("users", db_name="users")

# ----------------------------------------------------------- #

async def get_users():
  """Optimized O(log N) retrieval of user IDs using distinct"""
  if not await db.is_connected():
    return []
  # Filter for numeric IDs > 0 as per legacy logic
  return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Optimized O(1) existence check using find_one"""
  if not await db.is_connected():
    return False
  user_doc = await collection.find_one({"user": user})
  return bool(user_doc)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Atomic O(1) upsert to avoid redundant in-memory checks"""
  if not await db.is_connected():
    return
  await collection.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Atomic O(1) removal"""
  if not await db.is_connected():
    return
  await collection.delete_one({"user": user})
