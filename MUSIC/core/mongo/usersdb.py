from .base_db import db
import logging

logger = logging.getLogger(__name__)

# Standardized access through centralized db singleton
users_col = db.get_db("users").users_db


# ----------------------------------------------------------- #

async def get_users():
  """Optimized: Return list of all user IDs using native MongoDB distinct"""
  try:
      # Native distinct is O(1) in DB, vs O(N) loading everything to memory
      return await users_col.distinct("user")
  except Exception as e:
      logger.error(f"Error in get_users: {e}")
      return []

# ----------------------------------------------------------- #

async def get_user(user_id):
  """Optimized: Check existence using native find_one (O(1))"""
  try:
      # find_one is O(1) with index, vs O(N) searching in-memory list
      user = await users_col.find_one({"user": user_id}, {"_id": 1})
      return user is not None
  except Exception as e:
      logger.error(f"Error in get_user: {e}")
      return False
    
# ----------------------------------------------------------- #

async def add_user(user_id):
  """Optimized: Upsert user using native update_one"""
  try:
      # upsert prevents race conditions and is O(1)
      await users_col.update_one(
          {"user": user_id},
          {"$set": {"user": user_id}},
          upsert=True
      )
  except Exception as e:
      logger.error(f"Error in add_user: {e}")

# ----------------------------------------------------------- #

async def del_user(user_id):
  """Optimized: Delete user using native delete_one (O(1))"""
  try:
      await users_col.delete_one({"user": user_id})
  except Exception as e:
      logger.error(f"Error in del_user: {e}")
