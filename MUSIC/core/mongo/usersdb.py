from config import MONGO_URI
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_URI)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  # Bolt Optimization: Use distinct() to fetch only user IDs from the database.
  # This is much faster and more memory-efficient than fetching full documents.
  return await db.users.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  # Bolt Optimization: Use find_one() for O(1) existence check.
  # Previously fetched ALL users to check for one, which was O(n).
  return await db.users.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Bolt Optimization: Use update_one with upsert=True to avoid redundant existence check.
  # This is atomic and reduces database roundtrips.
  await db.users.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
  # Bolt Optimization: Simplify by using delete_one directly.
  # MongoDB handles non-existent documents naturally, no need to check existence first.
  await db.users.delete_one({"user": user})
