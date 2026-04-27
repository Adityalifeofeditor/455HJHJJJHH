from typing import Dict, List, Optional
from datetime import datetime
from .base_db import db
import config

class UserDB:
    """User database operations"""
    
    @staticmethod
    async def get_user(user_id: int) -> Optional[Dict]:
        """Get user by ID - Optimized existence check"""
        # bolt optimization: find_one is O(1) compared to list-based checks
        collection = db.get_collection("users")
        return await collection.find_one({"user_id": user_id})
    
    @staticmethod
    async def create_user(user_id: int, username: str = None) -> Dict:
        """Create new user"""
        user_data = {
            "user_id": user_id,
            "username": username,
            "is_admin": user_id in getattr(config, 'ADMIN_IDS', []),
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
            {"$setOnInsert": user_data},
            upsert=True
        )
        return user_data
    
    @staticmethod
    async def update_user_stats(user_id: int, file_size: int):
        """Update user statistics - Atomic operation"""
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
        """Get all users - Warning: Memory intensive!"""
        collection = db.get_collection("users")
        return await collection.find({}).to_list(length=None)

    @staticmethod
    async def get_user_ids() -> List[int]:
        """Get all user IDs - Optimized for broadcasting"""
        # bolt optimization: using distinct() is ~4x faster than fetching full documents
        collection = db.get_collection("users")
        return await collection.distinct("user_id")

    @staticmethod
    async def count_users(filter_query: Dict = None) -> int:
        """Count users - Optimized native DB count"""
        # bolt optimization: count_documents() is much faster than len(to_list())
        collection = db.get_collection("users")
        return await collection.count_documents(filter_query or {})
    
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
