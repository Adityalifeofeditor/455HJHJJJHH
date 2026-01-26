import logging
import psutil
import platform
import asyncio
import os
import sys
import time
from pyrogram import Client, filters
from pyrogram.types import (
    Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
)
from pyrogram.errors import UserIsBlocked, InputUserDeactivated

from config import ADMIN_IDS
from MUSIC import app
from MUSIC.core.mongo import admin_db, user_db
from MUSIC.core.utils import format_uptime, flood_control

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Bot Start Time ---
BOT_START_TIME = time.time()

# --- Helper Functions ---

async def is_admin(user_id: int) -> bool:
    """Checks if a user has admin privileges."""
    return user_id in ADMIN_IDS

# --- Main Admin Command ---

@Client.on_message(filters.command("admin") & filters.user(ADMIN_IDS))
async def admin_panel_command(client: Client, message: Message):
    """Displays the main admin control panel."""
    await _show_admin_panel(message)

# --- Callback Handler ---

async def handle_admin_callback(client: Client, query: CallbackQuery):
    """Handles all callbacks related to the admin module."""
    user_id = query.from_user.id
    if not await is_admin(user_id):
        await query.answer("❌ You are not authorized.", show_alert=True)
        return

    action = query.data.split('_', 1)[1]

    if action == "main":
        await _show_admin_panel(query.message)
    elif action == "restart":
        await query.message.edit_text("⚠️ **Confirm Restart**", reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Yes, Restart", callback_data="admin_confirm_restart")],
            [InlineKeyboardButton("❌ Cancel", callback_data="admin_main")]
        ]))
    elif action == "confirm_restart":
        await query.message.edit_text("🔄 Restarting...")
        os.execv(sys.executable, [sys.executable, "-m", "MUSIC"])
    elif action == "broadcast":
        await _handle_broadcast(client, query)
    
    await query.answer()

# --- Broadcast Logic with Flood Control ---

@flood_control
async def _send_broadcast_message(message: Message, user_id: int):
    """A helper function to send a single broadcast message, wrapped in the flood control decorator."""
    try:
        await message.copy(chat_id=user_id)
        return True
    except (UserIsBlocked, InputUserDeactivated):
        logger.warning(f"Broadcast failed for user {user_id}: User blocked or deactivated.")
        return False
    except Exception as e:
        logger.error(f"Broadcast failed for user {user_id}: {e}", exc_info=True)
        return False

async def _handle_broadcast(client: Client, query: CallbackQuery):
    """Handles the broadcast feature, asking for a message and sending it to all users."""
    await query.message.edit_text("**📢 Broadcast**\n\nPlease reply to this message with the content to broadcast. /cancel to abort.")

    try:
        async with app.listen(query.message.chat.id, filters.all, timeout=300) as listener:
            response = await listener
            if response.text == "/cancel":
                await response.reply("✅ Broadcast cancelled.")
                return

            all_users = await user_db.get_all_users()
            total_users = len(all_users)
            sent_count, failed_count = 0, 0
            
            progress_msg = await response.reply(f"📤 Broadcasting to `{total_users}` users...")

            for i, user in enumerate(all_users):
                if await _send_broadcast_message(response, user["user_id"]):
                    sent_count += 1
                else:
                    failed_count += 1
                
                if (i + 1) % 20 == 0 or (i + 1) == total_users:
                    await progress_msg.edit_text(
                        f"**📤 Progress**\n✅ Sent: `{sent_count}`\n❌ Failed: `{failed_count}`\n👥 Total: `{total_users}`"
                    )
    except asyncio.TimeoutError:
        await query.message.reply("⏰ Timed out.")
    finally:
        await _show_admin_panel(query.message)

# --- UI Helper ---

async def _show_admin_panel(message: Message):
    """Displays the main admin panel."""
    stats = {
        "uptime": time.time() - BOT_START_TIME,
        "total_users": len(await user_db.get_all_users()),
    }
    stats_text = (
        f"**📊 System Status:**\n"
        f" • **Uptime:** `{format_uptime(int(stats.get('uptime', 0)))}`\n"
        f" • **Users:** `{stats.get('total_users', 0)}`"
    )

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("📢 Broadcast", callback_data="admin_broadcast")],
        [InlineKeyboardButton("🔄 Restart", callback_data="admin_restart")]
    ])

    await message.edit_text(f"👑 **Admin Panel**\n\n{stats_text}", reply_markup=keyboard) if message.from_user else await message.reply(f"👑 **Admin Panel**\n\n{stats_text}", reply_markup=keyboard)
