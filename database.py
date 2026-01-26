import motor.motor_asyncio
from config import Config

class Database:
    def __init__(self):
        self._client = motor.motor_asyncio.AsyncIOMotorClient(Config.MONGO_URI)
        self.db = self._client[Config.DB_NAME]
        self.users = self.db.users
        self.admins = self.db.admins
        self.queue = self.db.queue
        self.settings = self.db.settings

    def get_collection(self, name: str):
        return self.db[name]

db = Database()
