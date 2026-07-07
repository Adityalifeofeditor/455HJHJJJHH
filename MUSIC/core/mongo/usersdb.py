from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
  """Optimized legacy get_users using native distinct"""
  return await db.users.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
  users = await get_users()
  if user in users:
    return True
  else:
    return False
    
# ----------------------------------------------------------- #

async def add_user(user):
  users = await get_users()
  if user in users:
    return
  else:
    await db.users.insert_one({"user": user})

# ----------------------------------------------------------- #

async def del_user(user):
  users = await get_users()
  if not user in users:
    return
  else:
    await db.users.delete_one({"user": user})




