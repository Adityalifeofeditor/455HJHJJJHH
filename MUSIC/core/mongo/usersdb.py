from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs with projection to reduce data transfer"""
  users_collection = db.get_collection("users")
  user_list = []
  async for user in users_collection.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """O(1) existence check using find_one"""
  users_collection = db.get_collection("users")
  return bool(await users_collection.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Atomic update with upsert to prevent race conditions and avoid O(N) check"""
  users_collection = db.get_collection("users")
  await users_collection.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Efficient deletion"""
  users_collection = db.get_collection("users")
  await users_collection.delete_one({"user": user})
