from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db.users_db = db


# ----------------------------------------------------------- #

async def get_users():
  """Returns a list of all user IDs. Optimized to use projection."""
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  """Checks if a user exists. Optimized to O(1) using find_one."""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Adds a user if they don't exist. Optimized to use atomic update_one with upsert."""
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Deletes a user. Optimized to use delete_one."""
  await db.users.delete_one({"user": user})
