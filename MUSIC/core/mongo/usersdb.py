from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # BOLT: Optimized using distinct() to offload ID extraction to the DB engine
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # BOLT: Optimized existence check using find_one (O(1) vs O(N))
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # BOLT: Optimized atomic upsert to avoid redundant O(N) check and race conditions
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # BOLT: Directly delete without redundant existence check
  await db.users.delete_one({"user": user})




