from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  # Optimization: Use projection to fetch only the "user" field, reducing data transfer.
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimization: Use find_one for O(1) existence check instead of fetching all users (O(N)).
  res = await db.users.find_one({"user": user})
  return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimization: Use atomic update_one with upsert=True to avoid O(N) pre-check and race conditions.
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimization: Use direct delete_one instead of O(N) pre-check.
  await db.users.delete_one({"user": user})
