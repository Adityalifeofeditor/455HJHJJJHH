from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  await db.users.update_one(
      {"user": user},
      {"$setOnInsert": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  await db.users.delete_one({"user": user})
