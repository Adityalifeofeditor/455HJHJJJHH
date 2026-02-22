from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs using optimized distinct operation"""
  # Performance: distinct() is significantly faster than manually building a list from a cursor
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists using O(1) find_one operation"""
  # Performance: find_one() avoids fetching the entire user list into memory
  if not isinstance(user, int) or user <= 0:
    return False
  return await db.users.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user using upsert to prevent duplicates and race conditions"""
  # Performance: Atomic update avoids pre-fetch check
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user from database"""
  await db.users.delete_one({"user": user})
