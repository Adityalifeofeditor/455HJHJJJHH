from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Fetch all user IDs efficiently using distinct."""
  collection = db.get_collection("users", "users")
  return await collection.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user_id):
  """Check if user exists using native O(1) find_one."""
  collection = db.get_collection("users", "users")
  return bool(await collection.find_one({"user": user_id}))
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """Add user using atomic update with upsert (O(1))."""
  collection = db.get_collection("users", "users")
  await collection.update_one(
    {"user": user_id},
    {"$set": {"user": user_id}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """Delete user using native delete operation."""
  collection = db.get_collection("users", "users")
  await collection.delete_one({"user": user_id})




