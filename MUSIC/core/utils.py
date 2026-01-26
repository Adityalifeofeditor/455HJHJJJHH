import time
import os
import math
import logging
from typing import Tuple
from datetime import datetime

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Formatting Utilities ---

def format_uptime(seconds: int) -> str:
    """
    Formats a duration in seconds into a human-readable string (e.g., 1d 2h 3m 4s).

    Args:
        seconds: The total duration in seconds.

    Returns:
        A formatted, human-readable uptime string.
    """
    if seconds <= 0:
        return "0s"

    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    
    parts = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs or not parts:
        parts.append(f"{int(secs)}s")

    return " ".join(parts)

def human_readable_size(size_bytes: int) -> str:
    """
    Converts a size in bytes into a human-readable format (e.g., 1.23 MB).

    Args:
        size_bytes: The size in bytes.

    Returns:
        A formatted, human-readable size string.
    """
    if size_bytes <= 0:
        return "0 B"
    
    size_name = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
    i = int(math.floor(math.log(size_bytes, 1024)))
    p = math.pow(1024, i)
    s = round(size_bytes / p, 2)
    return f"{s} {size_name[i]}"

def progress_bar(current: int, total: int, width: int = 10) -> str:
    """
    Generates a text-based progress bar string.

    Args:
        current: The current progress value.
        total: The total value to measure against.
        width: The display width of the bar.

    Returns:
        A string representing the progress bar.
    """
    if total <= 0:
        return f"[{'░' * width}] 0%"

    percent = min(100, (current / total) * 100)
    filled = int(width * current // total)
    bar = '█' * filled + '░' * (width - filled)
    
    return f"[{bar}] {percent:.1f}%"

# --- File and Time Utilities ---

def get_file_size(file_path: str) -> int:
    """
    Gets the size of a file in bytes, returning 0 if the file doesn't exist.

    Args:
        file_path: The path to the file.

    Returns:
        The file size in bytes, or 0 on error.
    """
    try:
        return os.path.getsize(file_path)
    except FileNotFoundError:
        logger.warning(f"File not found when checking size: {file_path}")
        return 0
    except Exception as e:
        logger.error(f"Error getting size for file {file_path}: {e}")
        return 0

def calculate_eta(current: int, total: int, start_time: float) -> str:
    """
    Calculates the estimated time remaining for a process.

    Args:
        current: The current progress value.
        total: The total value.
        start_time: The time when the process started (from time.time()).

    Returns:
        A human-readable ETA string (e.g., "1m 30s").
    """
    if current <= 0:
        return "N/A"

    elapsed = time.time() - start_time
    speed = current / elapsed
    
    if speed <= 0:
        return "N/A"

    remaining_bytes = total - current
    eta_seconds = int(remaining_bytes / speed)
    
    return format_uptime(eta_seconds)

def format_timestamp(timestamp: datetime = None) -> str:
    """
    Formats a datetime object into a standardized string format.

    Args:
        timestamp: The datetime object to format. Defaults to now().

    Returns:
        A formatted timestamp string (e.g., "2023-10-27 15:45:00").
    """
    if not timestamp:
        timestamp = datetime.now()
    
    return timestamp.strftime("%Y-%m-%d %H:%M:%S")
