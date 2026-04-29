from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db.users_db = db


# ----------------------------------------------------------- #

async def get_users():
  """Get all user IDs efficiently using distinct."""
  return await db.users_db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists efficiently using find_one."""
  return bool(await db.users_db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user efficiently using atomic update_one with upsert."""
  await db.users_db.users.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user directly."""
  await db.users_db.users.delete_one({"user": user})
