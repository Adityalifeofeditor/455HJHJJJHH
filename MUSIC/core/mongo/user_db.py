from typing import Dict, List, Optional
from datetime import datetime
from .base_db import db
import config

class UserDB:
    """User database operations"""
    
    @staticmethod
    async def get_user(user_id: int) -> Optional[Dict]:
        """Get user by ID"""
        if not await db.is_connected():
            return None
        
        collection = db.get_collection("users")
        # Try both user_id and legacy user field
        return await collection.find_one({"$or": [{"user_id": user_id}, {"user": user_id}]})
    
    @staticmethod
    async def create_user(user_id: int, username: str = None) -> Dict:
        """Create new user"""
        if not await db.is_connected():
            return {}
        
        user_data = {
            "user_id": user_id,
            "username": username,
            "is_admin": user_id in config.ADMIN_IDS,
            "is_premium": False,
            "is_banned": False,
            "download_count": 0,
            "total_size_processed": 0,
            "joined_at": datetime.now(),
            "last_active": datetime.now()
        }
        
        collection = db.get_collection("users")
        await collection.update_one(
            {"user_id": user_id},
            {"$set": user_data},
            upsert=True
        )
        return user_data
    
    @staticmethod
    async def update_user_stats(user_id: int, file_size: int):
        """Update user statistics"""
        if not await db.is_connected():
            return
        
        collection = db.get_collection("users")
        await collection.update_one(
            {"user_id": user_id},
            {
                "$inc": {
                    "download_count": 1,
                    "total_size_processed": file_size
                },
                "$set": {"last_active": datetime.now()}
            }
        )
    
    @staticmethod
    async def get_all_users() -> List[Dict]:
        """Get all users"""
        if not await db.is_connected():
            return []
        
        collection = db.get_collection("users")
        return await collection.find({}).to_list(length=None)

    @staticmethod
    async def count_users(filters: Dict = None) -> int:
        """Count users with optional filters"""
        if not await db.is_connected():
            return 0
        collection = db.get_collection("users")
        return await collection.count_documents(filters or {})

    @staticmethod
    async def get_all_user_ids() -> List[int]:
        """Get all user IDs efficiently"""
        if not await db.is_connected():
            return []
        collection = db.get_collection("users")
        # Get IDs from both users and users_db for compatibility
        ids = await collection.distinct("user_id")
        legacy_ids = await db.get_collection("users_db").distinct("user")
        return list(set(ids + legacy_ids))
