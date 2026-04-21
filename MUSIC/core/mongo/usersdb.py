from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

# Optimization: Bolt ⚡
# Using native MongoDB operations instead of fetching all users into memory for every check.
# This improves performance from O(N) to O(1) for existence checks and additions.

mongo = MongoCli(MONGO_DB)
# Fixed database selection based on legacy module expectations
db = mongo.users

# ----------------------------------------------------------- #

async def get_users():
  """Fetch only user IDs from database - Optimized with distinct"""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check user existence in O(1) using find_one"""
  return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user using atomic update with upsert to prevent duplicates efficiently"""
  await db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Remove user using native delete_one"""
  await db.users.delete_one({"user": user})
