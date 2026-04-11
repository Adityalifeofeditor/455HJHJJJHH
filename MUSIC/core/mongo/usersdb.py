from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Optimized to use distinct for faster retrieval of user IDs
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimized to O(1) lookup using find_one
  user_doc = await db.users.find_one({"user": user})
  return bool(user_doc)
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Atomic update with upsert to avoid fetching all users
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Direct deletion
  await db.users.delete_one({"user": user})




