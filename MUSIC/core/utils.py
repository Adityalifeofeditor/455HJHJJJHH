import time
import os
from typing import Tuple
from datetime import datetime

def format_uptime(seconds: int) -> str:
    """Format seconds to human readable time"""
    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    
    parts = []
    if days > 0:
        parts.append(f"{days}d")
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if seconds > 0 or not parts:
        parts.append(f"{seconds}s")
    
    return " ".join(parts)

def human_readable_size(size: int) -> str:
    """Convert bytes to human readable format"""
    if not size:
        return "0 B"
    
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    for unit in units:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    
    return f"{size:.2f} PB"

def progress_bar(current: int, total: int) -> str:
    """Generate progress bar string"""
    if total <= 0:
        return "[░░░░░░░░░░] 0%"
    
    percent = min((current / total) * 100, 100)
    filled = int(percent // 10)
    return f"[{'█'*filled}{'░'*(10-filled)}] {percent:.1f}%"

def get_file_size(path: str) -> int:
    """Get file size in bytes"""
    try:
        return os.path.getsize(path)
    except:
        return 0

def calculate_eta(current: int, total: int, elapsed: float) -> int:
    """Calculate ETA in seconds"""
    if current <= 0 or elapsed <= 0:
        return 0
    
    speed = current / elapsed
    remaining = total - current
    
    if speed <= 0:
        return 0
    
    return int(remaining / speed)

def format_timestamp(timestamp: datetime = None) -> str:
    """Format timestamp for display"""
    if not timestamp:
        timestamp = datetime.now()
    
    return timestamp.strftime("%Y-%m-%d %H:%M:%S")
