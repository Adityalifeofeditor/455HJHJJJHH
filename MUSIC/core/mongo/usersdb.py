import motor.motor_asyncio
from config import MONGO_DB

# Use the original database name 'users' and collection 'users_db' to avoid data loss
mongo = motor.motor_asyncio.AsyncIOMotorClient(MONGO_DB)
db = mongo.users
users_db = db.users_db

# ----------------------------------------------------------- #

async def get_users():
  user_list = []
  # Optimization: Use projection to only fetch the 'user' field
  async for user in users_db.find({"user": {"$gt": 0}}, {"user": 1, "_id": 0}):
    user_list.append(user['user'])
  return user_list

# ----------------------------------------------------------- #

async def get_user(user):
  # Optimization: Use O(1) find_one instead of O(N) in-memory check
  res = await users_db.find_one({"user": user})
  return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
  # Optimization: Use atomic update_one with upsert=True to avoid race conditions and O(N) check
  await users_db.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  # Optimization: Use delete_one directly
  await users_db.delete_one({"user": user})
