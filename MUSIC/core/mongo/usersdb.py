from config import MONGO_URI, DB_NAME
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

# Initialize client using optimized URI and database settings
mongo = MongoCli(MONGO_URI)
db = mongo[DB_NAME]

# Performance Note: Attributes like db.users are kept for legacy compatibility
# while methods are optimized to use native MongoDB operations.

async def get_users():
  """Optimized: Uses projection to reduce data transfer"""
  user_list = []
  async for user in db.users.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

async def get_user(user_id):
  """Optimized: O(1) existence check via find_one"""
  return bool(await db.users.find_one({"user": user_id}))
    
async def add_user(user_id):
  """Optimized: Atomic update with upsert=True prevents race conditions"""
  await db.users.update_one(
    {"user": user_id},
    {"$setOnInsert": {"user": user_id}},
    upsert=True
  )

async def del_user(user_id):
  """Optimized: Native delete_one for better performance"""
  await db.users.delete_one({"user": user_id})

# Compatibility mapping
db.users_db = db
