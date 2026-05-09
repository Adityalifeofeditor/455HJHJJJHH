from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  # Optimize: Use projection to fetch only the 'user' field, reducing data transfer
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimize: Use find_one for O(1) existence check instead of O(N) in-memory check
  return bool(await db.users.find_one({"user": user}, {"_id": 1}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimize: Use atomic update_one with upsert=True to eliminate in-memory check and race conditions
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimize: Directly delete the user without pre-checking existence in-memory
  await db.users.delete_one({"user": user})




