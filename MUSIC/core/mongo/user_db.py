from typing import Dict, List, Optional
from datetime import datetime
from .base_db import db
import config
import logging

logger = logging.getLogger(__name__)

class UserDB:
    """User database operations"""
    
    @staticmethod
    async def get_user(user_id: int) -> Optional[Dict]:
        """Get user by ID"""
        try:
            collection = db.get_collection("users")
            return await collection.find_one({"user_id": user_id})
        except Exception as e:
            logger.error(f"Error getting user {user_id}: {e}")
            return None
    
    @staticmethod
    async def create_user(user_id: int, username: str = None) -> Dict:
        """Create new user"""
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
        
        try:
            collection = db.get_collection("users")
            await collection.update_one(
                {"user_id": user_id},
                {"$set": user_data},
                upsert=True
            )
            return user_data
        except Exception as e:
            logger.error(f"Error creating user {user_id}: {e}")
            return {}
    
    @staticmethod
    async def update_user_stats(user_id: int, file_size: int):
        """Update user statistics"""
        try:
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
        except Exception as e:
            logger.error(f"Error updating stats for user {user_id}: {e}")
    
    @staticmethod
    async def get_all_users() -> List[Dict]:
        """Get all users"""
        try:
            collection = db.get_collection("users")
            return await collection.find({}).to_list(length=None)
        except Exception as e:
            logger.error(f"Error getting all users: {e}")
            return []

    @staticmethod
    async def count_users(filters: Dict = None) -> int:
        """Count users with filters (more efficient than getting all users)"""
        try:
            collection = db.get_collection("users")
            return await collection.count_documents(filters or {})
        except Exception as e:
            logger.error(f"Error counting users: {e}")
            return 0

    @staticmethod
    async def get_user_ids() -> List[int]:
        """Get all user IDs efficiently (for broadcasting)"""
        try:
            collection = db.get_collection("users")
            return await collection.distinct("user_id")
        except Exception as e:
            logger.error(f"Error getting user IDs: {e}")
            return []
    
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
