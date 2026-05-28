from .base_db import db

# Get the users collection once
users_db = db.get_collection("users")


# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs using projection to minimize data transfer"""
  user_list = []
  async for user in users_db.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """O(1) check for user existence using find_one"""
  user_data = await users_db.find_one({"user": user}, {"_id": 1})
  return user_data is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Atomic add_user using update_one with upsert=True"""
  await users_db.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Direct delete_one for specific user"""
  await users_db.delete_one({"user": user})
