from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Bolt Optimization: Use distinct instead of full collection iteration"""
  users_col = db.get_collection("users")
  return await users_col.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Bolt Optimization: Use find_one for O(1) check"""
  users_col = db.get_collection("users")
  return bool(await users_col.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Bolt Optimization: Use atomic update_one with upsert"""
  users_col = db.get_collection("users")
  await users_col.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  """Bolt Optimization: Direct delete_one"""
  users_col = db.get_collection("users")
  await users_col.delete_one({"user": user})
