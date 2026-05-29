from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  return bool(await db.users.find_one({"user": user}, {"_id": 1}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  await db.users.delete_one({"user": user})
