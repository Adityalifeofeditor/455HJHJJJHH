from typing import Dict, List, Optional
from datetime import datetime
from .base_db import db

class UserDB:
    """User database operations"""
    
    @staticmethod
    async def get_user(user_id: int) -> Optional[Dict]:
        """Get user by ID"""
        if not await db.is_connected():
            return None
        
        collection = db.get_collection("users")
        return await collection.find_one({"user_id": user_id})
    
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
        # Optimization: Avoid fetching all users into memory if not needed.
        # Consider using count_users() or get_user_ids() instead.
        return await collection.find({}).to_list(length=None)

    @staticmethod
    async def count_users() -> int:
        """Count total users using native MongoDB count"""
        if not await db.is_connected():
            return 0
        collection = db.get_collection("users")
        return await collection.count_documents({})

    @staticmethod
    async def count_premium_users() -> int:
        """Count premium users using native MongoDB count"""
        if not await db.is_connected():
            return 0
        collection = db.get_collection("users")
        return await collection.count_documents({"is_premium": True})

    @staticmethod
    async def count_banned_users() -> int:
        """Count banned users using native MongoDB count"""
        if not await db.is_connected():
            return 0
        collection = db.get_collection("users")
        return await collection.count_documents({"is_banned": True})

    @staticmethod
    async def get_user_ids() -> List[int]:
        """Get all user IDs using native distinct (efficient)"""
        if not await db.is_connected():
            return []
        collection = db.get_collection("users")
        return await collection.distinct("user_id")
    
    @staticmethod
    async def get_user_stats(user_id: int) -> Dict:
        """Get user statistics"""
        user = await UserDB.get_user(user_id)
        if not user:
            return {}
        
        return {
            "user_id": user.get("user_id"),
            "username": user.get("username"),
            "download_count": user.get("download_count", 0),
            "total_size_processed": user.get("total_size_processed", 0),
            "is_premium": user.get("is_premium", False),
            "is_banned": user.get("is_banned", False),
            "joined_at": user.get("joined_at"),
            "last_active": user.get("last_active")
        }
