from config import MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli


mongo = MongoCli(MONGO_DB)
db = mongo.users
db = db.users_db


# ----------------------------------------------------------- #

async def get_users():
    """Returns a list of all user IDs using optimized distinct query."""
    return await db.users.distinct("user", {"user": {"$gt": 0}})

# ----------------------------------------------------------- #

async def get_user(user):
    """Checks user existence using O(1) find_one query."""
    return bool(await db.users.find_one({"user": user}))
    
# ----------------------------------------------------------- #

async def add_user(user):
    """Adds a user using atomic upsert to prevent duplicates and race conditions."""
    await db.users.update_one(
        {"user": user},
        {"$set": {"user": user}},
        upsert=True
    )

# ----------------------------------------------------------- #

async def del_user(user):
    """Deletes a user directly using native MongoDB operation."""
    await db.users.delete_one({"user": user})




