from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Fetch all user IDs from the database. Optimized using native distinct()."""
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if a user exists in the database. Optimized using native find_one()."""
  user_data = await db.users.find_one({"user": user})
  return user_data is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add a new user to the database. Optimized using atomic update_one with upsert=True."""
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Remove a user from the database. Optimized to delete directly."""
  await db.users.delete_one({"user": user})
