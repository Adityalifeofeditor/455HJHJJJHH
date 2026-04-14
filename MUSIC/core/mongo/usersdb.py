from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
users_col = db.users_db.users


# ----------------------------------------------------------- #

async def get_users():
  """Get all valid user IDs using distinct for efficiency"""
  return await users_col.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists using efficient find_one ($O(1)$)"""
  return bool(await users_col.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user atomically using update_one with upsert ($O(1)$)"""
  await users_col.update_one(
    {"user": user},
    {"$setOnInsert": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user directly using delete_one ($O(1)$)"""
  await users_col.delete_one({"user": user})
