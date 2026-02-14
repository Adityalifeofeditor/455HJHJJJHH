from typing import Dict, List, Optional
from datetime import datetime
from .base_db import db
import config

class AdminDB:
    """Admin database operations"""
    
    @staticmethod
    async def get_admin_settings() -> Dict:
        """Get admin settings"""
        if not await db.is_connected():
            return {"free_mode": True}
        
        collection = db.get_collection("admin")
        settings = {}
        
        async for setting in collection.find({}):
            settings[setting["key"]] = setting.get("value")
        
        # Set defaults
        if "free_mode" not in settings:
            settings["free_mode"] = True
        
        return settings
    
    @staticmethod
    async def update_admin_setting(key: str, value) -> bool:
        """Update admin setting"""
        if not await db.is_connected():
            return False
        
        collection = db.get_collection("admin")
        await collection.update_one(
            {"key": key},
            {"$set": {"value": value, "updated_at": datetime.now()}},
            upsert=True
        )
        return True
    
    @staticmethod
    async def get_premium_users() -> List[Dict]:
        """Get all premium users"""
        if not await db.is_connected():
            return []
        
        users_col = db.get_collection("users")
        cursor = users_col.find({"is_premium": True})
        return await cursor.to_list(length=None)
    
    @staticmethod
    async def get_banned_users() -> List[Dict]:
        """Get all banned users"""
        if not await db.is_connected():
            return []
        
        users_col = db.get_collection("users")
        cursor = users_col.find({"is_banned": True})
        return await cursor.to_list(length=None)

    @staticmethod
    async def count_premium_users() -> int:
        """Native count for premium users"""
        if not await db.is_connected():
            return 0
        users_col = db.get_collection("users")
        return await users_col.count_documents({"is_premium": True})

    @staticmethod
    async def count_banned_users() -> int:
        """Native count for banned users"""
        if not await db.is_connected():
            return 0
        users_col = db.get_collection("users")
        return await users_col.count_documents({"is_banned": True})
