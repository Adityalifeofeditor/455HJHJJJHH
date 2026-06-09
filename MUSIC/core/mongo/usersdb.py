from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  if not await db.is_connected():
      return []

  collection = db.get_collection("users")
  user_list = []
  async for user in collection.find({"user": {"$gt": 0}}, {"user": 1}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  if not await db.is_connected():
      return False

  collection = db.get_collection("users")
  return await collection.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  if not await db.is_connected():
      return

  collection = db.get_collection("users")
  await collection.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  if not await db.is_connected():
      return

  collection = db.get_collection("users")
  await collection.delete_one({"user": user})
