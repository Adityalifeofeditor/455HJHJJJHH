from .base_db import db

# Optimization: Using centralized 'db' instance and native MongoDB operations
# to offload processing to the database and minimize memory usage/network transfer.

users_col = db.get_collection("users_db")

# ----------------------------------------------------------- #

async def get_users():
  """Returns a list of user IDs using a projection to minimize data transfer"""
  user_list = []
  # Optimization: Projection {"user": 1, "_id": 0} reduces payload size
  async for user in users_col.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Checks user existence using O(1) find_one lookup"""
  # Optimization: find_one is O(1) compared to O(N) in-memory check
  user_data = await users_col.find_one({"user": user})
  return bool(user_data)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Adds a user atomically using upsert to prevent race conditions"""
  # Optimization: Atomic update_one with upsert=True replaces existence check + insert
  await users_col.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Deletes a user using native delete_one"""
  # Optimization: Direct delete without pre-fetching list of users
  await users_col.delete_one({"user": user})
