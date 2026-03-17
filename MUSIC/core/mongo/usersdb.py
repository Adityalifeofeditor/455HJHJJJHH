from .base_db import db

# ------------------------------------------------------------------------- #
# PERFORMANCE OPTIMIZATION: All functions below use native MongoDB operations
# instead of O(N) full-collection fetches. This reduces memory usage and
# network latency significantly as the user base grows.
# ------------------------------------------------------------------------- #

async def get_users():
  """Returns a list of all user IDs using an efficient distinct query (O(N) on DB, but low memory transfer)"""
  collection = db.get_collection("users", db_name="users_db")
  return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  """Checks user existence in O(1) using a targeted query"""
  collection = db.get_collection("users", db_name="users_db")
  return bool(await collection.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Adds a user using an atomic upsert to prevent race conditions and redundant lookups"""
  collection = db.get_collection("users", db_name="users_db")
  await collection.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Deletes a user in O(1)"""
  collection = db.get_collection("users", db_name="users_db")
  await collection.delete_one({"user": user})
