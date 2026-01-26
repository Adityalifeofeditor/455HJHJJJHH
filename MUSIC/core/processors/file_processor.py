import os
import re
import logging
from typing import Dict, Any

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Filename and Caption Processing ---

def apply_filename_format(original_name: str, settings: Dict[str, Any]) -> str:
    """
    Applies user-defined formatting to a filename.

    Args:
        original_name: The original filename.
        settings: A dictionary of user settings for formatting.

    Returns:
        The newly formatted filename.
    """
    name, ext = os.path.splitext(original_name)
    
    # Text cleaning and replacement
    clean_words = settings.get("clean_words", [])
    for word in clean_words:
        name = name.replace(word, "")

    # Prefix and suffix
    name = f"{settings.get('prefix', '')}{name}{settings.get('suffix', '')}"

    # Rename format (e.g., "{original} - by me")
    rename_format = settings.get("rename_format", "{original}")
    formatted_name = rename_format.format(original=name)
    
    # Ensure a file extension is present
    if not ext:
        ext = '.mp3' # Default to mp3 if no extension exists

    final_name = f"{formatted_name}{ext}"
    logger.info(f"Formatted filename: '{original_name}' -> '{final_name}'")
    return final_name

def apply_caption_format(original_caption: str, settings: Dict[str, Any]) -> str:
    """
    Applies user-defined formatting to a caption.

    Args:
        original_caption: The original caption text.
        settings: A dictionary of user settings for formatting.

    Returns:
        The newly formatted caption.
    """
    caption = original_caption or ""
    
    # Clean words from the caption
    clean_words = settings.get("clean_words", [])
    for word in clean_words:
        caption = caption.replace(word, "")

    # Add header and footer
    header = settings.get("caption_header", "")
    footer = settings.get("caption_footer", "")
    
    if header:
        caption = f"{header}\n{caption}"
    if footer:
        caption = f"{caption}\n{footer}"

    return caption.strip()

def validate_filename(filename: str) -> str:
    """
    Sanitizes a filename by removing invalid characters and limiting its length.

    Args:
        filename: The filename to sanitize.

    Returns:
        A safe, valid filename.
    """
    # Remove characters that are invalid in most filesystems
    sanitized_name = re.sub(r'[<>:"/\\|?*]', '_', filename)
    
    # Limit the total filename length to avoid filesystem errors
    if len(sanitized_name) > 255:
        name, ext = os.path.splitext(sanitized_name)
        # Truncate the name part and preserve the extension
        name = name[:255 - len(ext) - 1]
        sanitized_name = f"{name}{ext}"
        logger.warning(f"Truncated long filename to: {sanitized_name}")

    return sanitized_name
