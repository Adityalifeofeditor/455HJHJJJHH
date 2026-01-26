from typing import Dict, List, Optional
from datetime import datetime
from .base_db import db

class QueueDB:
    """Queue database operations"""
    
    @staticmethod
    async def add_to_queue(user_id: int, task: Dict) -> bool:
        """Add task to user's queue"""
        if not await db.is_connected():
            return False
        
        collection = db.get_collection("queue")
        await collection.update_one(
            {"_id": user_id},
            {
                "$push": {"queue": task},
                "$setOnInsert": {
                    "active": False,
                    "cancel": False,
                    "created_at": datetime.now(),
                    "updated_at": datetime.now()
                }
            },
            upsert=True
        )
        
        # Update statistics
        stats_col = db.get_collection("stats")
        await stats_col.update_one(
            {"_id": "total_files"},
            {"$inc": {"count": 1}},
            upsert=True
        )
        
        return True
    
    @staticmethod
    async def get_queue(user_id: int) -> Dict:
        """Get user's queue"""
        if not await db.is_connected():
            return {"total": 0, "queue": [], "active": False}
        
        collection = db.get_collection("queue")
        data = await collection.find_one({"_id": user_id})
        
        if not data:
            return {"total": 0, "queue": [], "active": False}
        
        queue = data.get("queue", [])
        return {
            "total": len(queue),
            "queue": queue,
            "active": data.get("active", False),
            "cancel": data.get("cancel", False)
        }
    
    @staticmethod
    async def remove_from_queue(user_id: int, task_index: int = 0) -> bool:
        """Remove task from queue"""
        if not await db.is_connected():
            return False
        
        collection = db.get_collection("queue")
        
        if task_index == 0:
            # Remove first task
            await collection.update_one(
                {"_id": user_id},
                {"$pop": {"queue": -1}}
            )
        else:
            # Remove specific task
            data = await collection.find_one({"_id": user_id})
            if data and data.get("queue"):
                queue = data["queue"]
                if 0 <= task_index < len(queue):
                    del queue[task_index]
                    await collection.update_one(
                        {"_id": user_id},
                        {"$set": {"queue": queue}}
                    )
        
        return True
    
    @staticmethod
    async def clear_queue(user_id: int) -> bool:
        """Clear user's entire queue"""
        if not await db.is_connected():
            return False
        
        collection = db.get_collection("queue")
        await collection.update_one(
            {"_id": user_id},
            {"$set": {"queue": [], "active": False, "cancel": False}}
        )
        return True
    
    @staticmethod
    async def set_queue_active(user_id: int, active: bool) -> bool:
        """Set queue active status"""
        if not await db.is_connected():
            return False
        
        collection = db.get_collection("queue")
        await collection.update_one(
            {"_id": user_id},
            {"$set": {"active": active}}
        )
        return True
