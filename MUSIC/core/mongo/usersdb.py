from .base_db import db

# Use the centralized db handler's "users" collection within the "users" database.
# Legacy code showed: db = mongo.users; db = db.users_db; db.users.find(...)
# This indicates database="users" and collection="users".
# (The "db = db.users_db" in legacy code was likely a redundant or incorrect assignment
# that was immediately overridden by "db.users" in the query).
users_db = db.get_collection("users", db_name="users")

# ----------------------------------------------------------- #

async def get_users():
  """Fetch all user IDs efficiently using MongoDB distinct()"""
  return await users_db.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user_id):
  """O(1) existence check using find_one"""
  user = await users_db.find_one({"user": user_id})
  return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """O(1) insertion using update_one with upsert"""
  await users_db.update_one(
    {"user": user_id},
    {"$set": {"user": user_id}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  """O(1) deletion"""
  await users_db.delete_one({"user": user_id})




