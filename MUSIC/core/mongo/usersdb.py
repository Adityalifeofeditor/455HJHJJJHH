from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  return await db.users.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user_id):
  user = await db.users.find_one({"$or": [{"user": user_id}, {"user_id": user_id}]})
  return bool(user)
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  await db.users.update_one(
    {"$or": [{"user": user_id}, {"user_id": user_id}]},
    {"$set": {"user": user_id}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user_id):
  await db.users.delete_one({"$or": [{"user": user_id}, {"user_id": user_id}]})




