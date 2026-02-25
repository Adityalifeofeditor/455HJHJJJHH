from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Fetch all user IDs using distinct() for better performance and lower memory usage"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists using O(1) find_one() instead of searching O(N) list"""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user using update_one with upsert to avoid redundant lookup and ensure atomicity"""
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user using direct delete_one()"""
  await db.users.delete_one({"user": user})




