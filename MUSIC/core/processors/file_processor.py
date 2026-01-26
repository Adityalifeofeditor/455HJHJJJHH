import os
from typing import Dict

def apply_filename_format(original_name: str, settings: Dict) -> str:
    """Apply filename formatting based on settings"""
    name, ext = os.path.splitext(original_name)
    
    # Apply remove text
    remove_text = settings.get("remove_text", "")
    if remove_text:
        name = name.replace(remove_text, "")
    
    # Apply replace text
    replace_text = settings.get("replace_text", "")
    replace_with = settings.get("replace_with", "")
    if replace_text and replace_with:
        name = name.replace(replace_text, replace_with)
    
    # Apply prefix and suffix
    prefix = settings.get("prefix", "")
    suffix = settings.get("suffix", "")
    name = f"{prefix}{name}{suffix}"
    
    # Apply rename format
    rename_format = settings.get("rename_format", "{original}")
    if rename_format != "{original}":
        name = rename_format.format(original=name)
    
    # Ensure we have an extension
    if not ext and not name.endswith('.mp3'):
        ext = '.mp3'
    
    return f"{name}{ext}"

def apply_caption_format(original_caption: str, settings: Dict) -> str:
    """Apply caption formatting based on settings"""
    caption = original_caption or ""
    
    # Apply remove text
    remove_text = settings.get("remove_text", "")
    if remove_text:
        caption = caption.replace(remove_text, "")
    
    # Apply replace text
    replace_text = settings.get("replace_text", "")
    replace_with = settings.get("replace_with", "")
    if replace_text and replace_with:
        caption = caption.replace(replace_text, replace_with)
    
    # Apply header and footer
    header = settings.get("caption_header", "")
    footer = settings.get("caption_footer", "")
    
    if header:
        caption = f"{header}\n{caption}" if caption else header
    if footer:
        caption = f"{caption}\n{footer}" if caption else footer
    
    return caption

def validate_filename(filename: str) -> str:
    """Clean filename for safe usage"""
    # Remove invalid characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    
    # Limit length
    if len(filename) > 255:
        name, ext = os.path.splitext(filename)
        filename = name[:200] + ext
    
    return filename
