from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Bolt ⚡: Optimized using distinct() to fetch only the required field from all documents.
  # This is much faster and memory-efficient than manual iteration.
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  # Bolt ⚡: Optimized from O(N) to O(1) by using find_one() instead of fetching all users into a list.
  # This significantly reduces database load and memory usage as the user base grows.
  res = await db.users.find_one({"user": user})
  return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Bolt ⚡: Optimized to use update_one with upsert=True.
  # This performs the existence check and insertion in a single database operation.
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Bolt ⚡: Optimized to delete the user directly.
  # MongoDB handles the case where the user doesn't exist efficiently.
  await db.users.delete_one({"user": user})
