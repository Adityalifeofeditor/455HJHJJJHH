from config import MONGO_URI as MONGO_DB
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli

# Initialize MongoDB client and target the 'users_db' collection in the 'users' database.
# Using native MongoDB operators improves performance from O(N) to O(1) by avoiding
# loading the entire user collection into application memory for existence checks.
mongo = MongoCli(MONGO_DB)
db = mongo['users']['users_db']

# ----------------------------------------------------------- #

async def get_users():
    """
    Returns a list of all user IDs.
    Optimization: Uses native MongoDB 'distinct' to fetch only the required field
    from the index, significantly reducing data transfer and memory usage.
    """
    return await db.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
    """
    Checks if a user exists in the database.
    Optimization: Uses O(1) find_one instead of O(N) in-memory check.
    """
    res = await db.find_one({"user": user})
    return bool(res)
    
# ----------------------------------------------------------- #

async def add_user(user):
    """
    Adds a user to the database if they don't already exist.
    Optimization: Uses update_one with upsert=True to perform a single atomic operation
    instead of an expensive fetch followed by a conditional insert.
    """
    await db.update_one({"user": user}, {"$set": {"user": user}}, upsert=True)

# ----------------------------------------------------------- #

async def del_user(user):
    """
    Removes a user from the database.
    Optimization: Uses native delete_one, avoiding the O(N) check.
    """
    await db.delete_one({"user": user})
