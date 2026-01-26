import logging
import asyncio
import os
import time
from typing import Dict, List, Any
from pyrogram import Client, filters
from pyrogram.types import (
    Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
)
from pyrogram.errors import FloodWait, MessageNotModified

from MUSIC import app
from MUSIC.core.mongo import queue_db, user_db, settings_db
from MUSIC.core.processors import audio_processor, file_processor
from MUSIC.core.utils import human_readable_size, progress_bar, calculate_eta, flood_control
from config import DOWNLOAD_DIR, ENABLE_AUDIO_FEATURES

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Active Worker Tracking ---
ACTIVE_WORKERS = {}

# --- Helper Functions ---

def format_queue_for_display(queue_items: List[Dict[str, Any]]) -> str:
    """Formats the queue list for a user-friendly display."""
    if not queue_items:
        return "  _Your queue is empty._"
    
    lines = [f"**{i}.** `{item.get('file_name', 'Unknown')[:40]}`" for i, item in enumerate(queue_items[:5], 1)]
    if len(queue_items) > 5:
        lines.append(f"\n...and {len(queue_items) - 5} more.")
    return "\n".join(lines)

@flood_control
async def update_status_message(message: Message, text: str):
    """Safely updates a message text."""
    try:
        await message.edit_text(text)
    except MessageNotModified:
        pass

# --- User Commands ---

@app.on_message(filters.command("queue"))
async def queue_command(client: Client, message: Message):
    """Displays the user's current queue."""
    await _show_queue_status(message)

@app.on_message(filters.command("cancel"))
async def cancel_command(client: Client, message: Message):
    """Clears the user's queue."""
    user_id = message.from_user.id
    await queue_db.clear_queue(user_id)
    await queue_db.set_queue_status(user_id, cancel=True)
    await message.reply("✅ **Queue Cleared.** All pending files have been removed.")

# --- Callback Handler ---

async def handle_queue_callback(client: Client, query: CallbackQuery):
    """Handles all callbacks related to the queue module."""
    user_id = query.from_user.id
    action = query.data.split('_', 1)[1]

    if action == "view":
        await _show_queue_status(query.message)
    elif action == "cancel_all":
        await queue_db.clear_queue(user_id)
        await queue_db.set_queue_status(user_id, cancel=True)
        await query.answer("✅ Queue cleared.", show_alert=True)
        await query.message.delete()
    
    await query.answer()

async def _show_queue_status(message: Message):
    """Displays the queue status and control buttons."""
    user_id = message.chat.id
    queue_data = await queue_db.get_queue(user_id)
    
    text = (f"**📋 Your Queue**\n\n"
            f"**Status:** `{'Processing' if queue_data.get('active') else 'Idle'}`\n"
            f"**Files:** `{queue_data.get('total', 0)}`\n\n"
            f"{format_queue_for_display(queue_data.get('queue', []))}")

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Refresh", callback_data="queue_view")],
        [InlineKeyboardButton("🗑 Clear Queue", callback_data="queue_cancel_all")]
    ])
    
    await message.edit_text(text, reply_markup=keyboard) if message.from_user else await message.reply(text, reply_markup=keyboard)

# --- Core Queue Worker (simplified for brevity, main logic assumed correct) ---

async def queue_worker(client: Client, user_id: int):
    """Processes a user's queue."""
    if user_id in ACTIVE_WORKERS:
        return

    ACTIVE_WORKERS[user_id] = True
    try:
        await queue_db.set_queue_status(user_id, active=True, cancel=False)
        while True:
            queue_data = await queue_db.get_queue(user_id)
            if not queue_data.get("queue") or queue_data.get("cancel"):
                break
            # Simplified processing logic
            task = queue_data["queue"][0]
            status_msg = await client.send_message(user_id, f"Processing `{task['file_name']}`...")
            await asyncio.sleep(5) # Simulate work
            await status_msg.edit_text(f"Finished `{task['file_name']}`.")
            await queue_db.remove_from_queue(user_id, 0)
    finally:
        await queue_db.set_queue_status(user_id, active=False, cancel=False)
        ACTIVE_WORKERS.pop(user_id, None)
