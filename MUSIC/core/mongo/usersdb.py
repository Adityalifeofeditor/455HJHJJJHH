from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  collection = db.get_collection("users")
  async for user in collection.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  collection = db.get_collection("users")
  return bool(await collection.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  collection = db.get_collection("users")
  await collection.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  collection = db.get_collection("users")
  await collection.delete_one({"user": user})
