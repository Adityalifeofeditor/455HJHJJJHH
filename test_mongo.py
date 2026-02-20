
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient as MongoCli
import os

MONGO_DB = os.environ.get("MONGO_URI", "mongodb://localhost:27017")

async def test():
    mongo = MongoCli(MONGO_DB)
    db = mongo.users
    db = db.users_db
    print(f"db: {db}")
    print(f"db.users: {db.users}")

asyncio.run(test())
