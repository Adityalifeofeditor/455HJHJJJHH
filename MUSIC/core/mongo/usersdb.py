from .base_db import db


# ----------------------------------------------------------- #

async def get_users():
  """
  Optimized: Uses projection to only fetch 'user' field, reducing data transfer.
  """
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """
  Optimized: Uses find_one for O(1) existence check instead of fetching all users.
  """
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """
  Optimized: Uses atomic update_one with upsert=True to avoid pre-fetch check.
  """
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """
  Optimized: Direct delete_one by ID.
  """
  await db.users.delete_one({"user": user})




