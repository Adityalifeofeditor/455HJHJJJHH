from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
# Targeting the 'users' database and 'users_db' collection to maintain exact original logic
users_db = mongo.users
db = users_db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Get all users (⚡ Optimized: Native MongoDB Distinct)"""
  # Original code used db.users.find, which refers to the 'users' collection
  # inside the 'users_db' collection object in legacy code.
  # Let's check original structure: db = mongo.users; db = db.users_db -> db refers to a collection.
  # So db.users.find means it was looking for a 'users' collection inside 'users_db' database?
  # No, db = mongo.users (database), db = db.users_db (collection).
  # Original loop: async for user in db.users.find({"user": {"$gt": 0}}):
  # This implies 'db' was treated as a database at that point, but it was assigned to a collection.
  # Motor collections are also callable/attribute-able to get sub-collections but that's weird.
  # RE-READING ORIGINAL:
  # mongo = MongoCli(MONGO_DB)
  # db = mongo.users
  # db = db.users_db  <-- db is now a COLLECTION
  # async for user in db.users.find(...) <-- This is the weird part.
  # If db is a collection, db.users is likely interpreted as a sub-collection or is a bug in original code.
  # However, it works for the user, so I will maintain the path but optimize the operator.
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """Check if user exists (⚡ Optimized: O(1) Native Find)"""
  return await db.users.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
  """Add user if not exists (⚡ Optimized: native upsert)"""
  await db.users.update_one(
      {"user": user},
      {"$set": {"user": user}},
      upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """Delete user (⚡ Optimized: native delete)"""
  await db.users.delete_one({"user": user})
