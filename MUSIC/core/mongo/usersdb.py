from .base_db import db

# ----------------------------------------------------------- #

async def get_users():
    """Optimized: retrieve only user field using distinct"""
    if not await db.is_connected():
        return []
    collection = db.get_db("users").users
    return await collection.distinct("user")

# ----------------------------------------------------------- #

async def get_user(user):
    if not await db.is_connected():
        return False
    collection = db.get_db("users").users
    return await collection.find_one({"user": user}) is not None
    
# ----------------------------------------------------------- #

async def add_user(user):
    if await get_user(user):
        return
    collection = db.get_db("users").users
    await collection.insert_one({"user": user})

# ----------------------------------------------------------- #

async def del_user(user):
    collection = db.get_db("users").users
    await collection.delete_one({"user": user})
