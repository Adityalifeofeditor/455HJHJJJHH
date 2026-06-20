from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # ⚡ Optimization: Use distinct() for server-side ID retrieval, reducing bandwidth and memory vs. O(N) full-scan.
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # ⚡ Optimization: Use find_one() for O(1) server-side existence check, replacing O(N) in-memory list search.
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  # ⚡ Optimization: Use update_one with upsert=True for an atomic check-and-insert operation.
  # This eliminates the need to fetch the entire user list and prevents race conditions.
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # ⚡ Optimization: Use delete_one directly to offload the search and deletion to MongoDB.
  await db.users.delete_one({"user": user})




