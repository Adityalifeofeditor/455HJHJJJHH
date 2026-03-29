from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """
  Efficiently retrieve a list of user IDs using distinct().
  Optimization: O(N) -> O(1) in terms of data transfer.
  """
  return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
  """
  Check if a user exists using find_one().
  Optimization: O(N) (in-memory list check) -> O(1) (native query).
  """
  user_data = await db.users.find_one({"user": user})
  return bool(user_data)
    
# ----------------------------------------------------------- #

async def add_user(user):
  """
  Add a user if they don't already exist using upsert.
  Optimization: O(N) (pre-lookup) -> Atomic update (O(1)).
  """
  await db.users.update_one(
    {"user": user},
    {"$set": {"user": user}},
    upsert=True
  )

# ----------------------------------------------------------- #

async def del_user(user):
  """
  Delete a user if they exist.
  Optimization: O(N) (pre-lookup) -> Direct delete (O(1)).
  """
  await db.users.delete_one({"user": user})
