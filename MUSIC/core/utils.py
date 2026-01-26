import time
import os
import math
import logging
import asyncio
from typing import Callable, Any
from functools import wraps
from pyrogram.errors import FloodWait

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Flood Control Decorator ---

def flood_control(func: Callable) -> Callable:
    """
    A decorator to handle Telegram's FloodWait exceptions.
    It automatically waits the required time and retries the function.
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        while True:
            try:
                return await func(*args, **kwargs)
            except FloodWait as e:
                wait_time = e.value + 2  # Add a small buffer
                logger.warning(f"FloodWait exception in {func.__name__}: waiting for {wait_time} seconds before retrying.")
                await asyncio.sleep(wait_time)
            except Exception as e:
                logger.error(f"An unhandled exception occurred in {func.__name__}: {e}", exc_info=True)
                # For other errors, we don't retry, just re-raise
                raise
    return wrapper

# --- Formatting Utilities (keeping existing functions) ---

def format_uptime(seconds: int) -> str:
    """Formats a duration in seconds into a human-readable string."""
    if seconds <= 0: return "0s"
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    parts = []
    if days: parts.append(f"{days}d")
    if hours: parts.append(f"{hours}h")
    if minutes: parts.append(f"{minutes}m")
    if secs or not parts: parts.append(f"{int(secs)}s")
    return " ".join(parts)

def human_readable_size(size_bytes: int) -> str:
    """Converts a size in bytes into a human-readable format."""
    if size_bytes <= 0: return "0 B"
    size_name = ("B", "KB", "MB", "GB", "TB")
    i = int(math.floor(math.log(size_bytes, 1024)))
    p = math.pow(1024, i)
    s = round(size_bytes / p, 2)
    return f"{s} {size_name[i]}"

def progress_bar(current: int, total: int, width: int = 10) -> str:
    """Generates a text-based progress bar string."""
    if total <= 0: return f"[{'░' * width}] 0%"
    percent = min(100, (current / total) * 100)
    filled = int(width * current // total)
    bar = '█' * filled + '░' * (width - filled)
    return f"[{bar}] {percent:.1f}%"

def calculate_eta(current: int, total: int, start_time: float) -> str:
    """Calculates the estimated time remaining for a process."""
    if current <= 0: return "N/A"
    elapsed = time.time() - start_time
    speed = current / elapsed
    if speed <= 0: return "N/A"
    remaining_bytes = total - current
    eta_seconds = int(remaining_bytes / speed)
    return format_uptime(eta_seconds)
