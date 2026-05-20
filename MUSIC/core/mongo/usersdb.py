from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  await db.users.delete_one({"user": user})
