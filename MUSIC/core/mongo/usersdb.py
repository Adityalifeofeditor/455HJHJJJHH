from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  # Using 'users_db' collection to maintain data continuity as per legacy schema
  async for user in db.get_collection("users_db").find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimized O(1) lookup
  return bool(await db.get_collection("users_db").find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Atomic update with upsert to prevent redundant O(N) lookups
  await db.get_collection("users_db").update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  await db.get_collection("users_db").delete_one({"user": user})
