from datetime import datetime
import logging
from typing import Dict, List, Any

from motor.motor_asyncio import AsyncIOMotorCollection
from .base_db import get_collection

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Queue Management Functions ---

async def add_to_queue(user_id: int, task: Dict[str, Any]) -> bool:
    """
    Adds a task to a user's queue.

    Args:
        user_id: The ID of the user.
        task: The task to add to the queue.

    Returns:
        True if the task was added successfully, False otherwise.
    """
    try:
        queue_collection: AsyncIOMotorCollection = get_collection("queue")
        await queue_collection.update_one(
            {"_id": user_id},
            {
                "$push": {"queue": task},
                "$set": {"updated_at": datetime.now()},
                "$setOnInsert": {
                    "active": False,
                    "cancel": False,
                    "created_at": datetime.now()
                }
            },
            upsert=True
        )

        # Update total file statistics
        stats_collection: AsyncIOMotorCollection = get_collection("stats")
        await stats_collection.update_one(
            {"_id": "total_files"},
            {"$inc": {"count": 1}},
            upsert=True
        )
        logger.info(f"Task added to queue for user {user_id}")
        return True
    except Exception as e:
        logger.error(f"Error adding to queue for user {user_id}: {e}")
        return False

async def get_queue(user_id: int) -> Dict[str, Any]:
    """
    Retrieves a user's queue from the database.

    Args:
        user_id: The ID of the user.

    Returns:
        A dictionary representing the user's queue.
    """
    default_queue = {"total": 0, "queue": [], "active": False, "cancel": False}
    try:
        queue_collection: AsyncIOMotorCollection = get_collection("queue")
        data = await queue_collection.find_one({"_id": user_id})

        if not data:
            return default_queue

        queue = data.get("queue", [])
        return {
            "total": len(queue),
            "queue": queue,
            "active": data.get("active", False),
            "cancel": data.get("cancel", False)
        }
    except Exception as e:
        logger.error(f"Error getting queue for user {user_id}: {e}")
        return default_queue

async def remove_from_queue(user_id: int, task_index: int = 0) -> bool:
    """
    Removes a task from the user's queue by its index.

    Args:
        user_id: The ID of the user.
        task_index: The index of the task to remove (default is 0, the first item).

    Returns:
        True if removal was successful, False otherwise.
    """
    try:
        queue_collection: AsyncIOMotorCollection = get_collection("queue")
        
        # To remove an item by index, we can unset it and then pull nulls.
        # This is an atomic way to remove an item by its position.
        await queue_collection.update_one(
            {"_id": user_id},
            {"$unset": {f"queue.{task_index}": 1}}
        )
        await queue_collection.update_one(
            {"_id": user_id},
            {"$pull": {"queue": None}}
        )
        
        logger.info(f"Removed task at index {task_index} for user {user_id}")
        return True
    except Exception as e:
        logger.error(f"Error removing from queue for user {user_id}: {e}")
        return False

async def clear_queue(user_id: int) -> bool:
    """
    Clears the entire queue for a user.

    Args:
        user_id: The ID of the user.

    Returns:
        True if the queue was cleared successfully, False otherwise.
    """
    try:
        queue_collection: AsyncIOMotorCollection = get_collection("queue")
        await queue_collection.update_one(
            {"_id": user_id},
            {"$set": {"queue": [], "active": False, "cancel": False}}
        )
        logger.info(f"Cleared queue for user {user_id}")
        return True
    except Exception as e:
        logger.error(f"Error clearing queue for user {user_id}: {e}")
        return False

async def set_queue_status(user_id: int, active: bool = None, cancel: bool = None) -> bool:
    """
    Sets the 'active' or 'cancel' status of a user's queue.

    Args:
        user_id: The ID of the user.
        active: The active status to set (optional).
        cancel: The cancel status to set (optional).

    Returns:
        True if successful, False otherwise.
    """
    try:
        queue_collection: AsyncIOMotorCollection = get_collection("queue")
        update_doc = {}
        if active is not None:
            update_doc["active"] = active
        if cancel is not None:
            update_doc["cancel"] = cancel
        
        if not update_doc:
            return False

        await queue_collection.update_one(
            {"_id": user_id},
            {"$set": update_doc}
        )
        logger.info(f"Set queue status for user {user_id}: {update_doc}")
        return True
    except Exception as e:
        logger.error(f"Error setting queue status for user {user_id}: {e}")
        return False
