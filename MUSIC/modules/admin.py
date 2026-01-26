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

from config import ADMIN_IDS, OWNER_ID
from MUSIC import app
from MUSIC.core.mongo import admin_db, user_db, queue_db
from MUSIC.core.utils import format_uptime, human_readable_size, format_timestamp

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Bot Start Time ---
BOT_START_TIME = time.time()

# --- Helper Functions ---

async def is_admin(user_id: int) -> bool:
    """Checks if a user has admin privileges."""
    return user_id in ADMIN_IDS

async def log_action(app: Client, admin_id: int, action: str, description: str):
    """Logs an admin action."""
    logger.info(f"ADMIN ACTION by {admin_id}: {action} - {description}")

async def get_system_stats() -> dict:
    """Gathers system and bot statistics."""
    return {
        "uptime": time.time() - BOT_START_TIME,
        "cpu": psutil.cpu_percent(),
        "memory": psutil.virtual_memory().percent,
        "total_users": len(await user_db.get_all_users()),
        "total_banned": len(await user_db.get_banned_users()),
    }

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
    elif action == "close":
        await query.message.delete()
    elif action == "restart":
        await query.message.edit_text(
            "⚠️ **Confirm Restart**\n\nAre you sure you want to restart the bot?",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Yes, Restart", callback_data="admin_confirm_restart")],
                [InlineKeyboardButton("❌ Cancel", callback_data="admin_main")]
            ])
        )
    elif action == "confirm_restart":
        await query.message.edit_text("🔄 Restarting...")
        os.execv(sys.executable, [sys.executable, "-m", "MUSIC"])
    elif action == "broadcast":
        await _handle_broadcast(client, query)
    elif action in ["ban", "unban", "add_premium", "remove_premium"]:
        await _handle_user_management_actions(client, query, action)
    
    await query.answer()

# --- UI & Action Helpers ---

async def _show_admin_panel(message: Message):
    """Displays the main admin panel."""
    stats = await get_system_stats()
    stats_text = (
        f"**📊 System Status:**\n"
        f" • **Uptime:** `{format_uptime(int(stats.get('uptime', 0)))}`\n"
        f" • **Users:** `{stats.get('total_users', 0)}`"
    )
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🚫 Ban", callback_data="admin_ban"), InlineKeyboardButton("✅ Unban", callback_data="admin_unban")],
        [InlineKeyboardButton("👑 Add Premium", callback_data="admin_add_premium"), InlineKeyboardButton("🗑 Remove Premium", callback_data="admin_remove_premium")],
        [InlineKeyboardButton("📢 Broadcast", callback_data="admin_broadcast"), InlineKeyboardButton("🔄 Restart", callback_data="admin_restart")],
        [InlineKeyboardButton("❌ Close", callback_data="admin_close")]
    ])
    
    await message.edit_text(f"👑 **Admin Panel**\n\n{stats_text}", reply_markup=keyboard) if message.from_user else await message.reply(f"👑 **Admin Panel**\n\n{stats_text}", reply_markup=keyboard)

async def _handle_user_management_actions(client: Client, query: CallbackQuery, action: str):
    """Handles user management tasks like ban, unban, premium."""
    await query.message.edit_text(f"**📝 Send me the User ID to {action}.**\n\n/cancel to abort.")
    try:
        async with app.listen(query.message.chat.id, filters.text, timeout=120) as listener:
            response = await listener
            if response.text == "/cancel":
                await response.reply("✅ Operation cancelled.")
                return

            try:
                user_id = int(response.text.strip())
                if action == "ban": await user_db.update_user_settings(user_id, {"is_banned": True})
                elif action == "unban": await user_db.update_user_settings(user_id, {"is_banned": False})
                elif action == "add_premium": await user_db.update_user_settings(user_id, {"is_premium": True})
                elif action == "remove_premium": await user_db.update_user_settings(user_id, {"is_premium": False})
                await response.reply(f"✅ Success! User `{user_id}` has been updated.")
            except (ValueError, TypeError):
                await response.reply("❌ Invalid User ID.")
    finally:
        await _show_admin_panel(query.message)

async def _handle_broadcast(client: Client, query: CallbackQuery):
    """Handles the broadcast feature."""
    await query.message.edit_text("**📢 Broadcast**\n\nPlease reply to this message with the content you want to broadcast. /cancel to abort.")
    try:
        async with app.listen(query.message.chat.id, filters.all, timeout=300) as listener:
            response = await listener
            if response.text == "/cancel":
                await response.reply("✅ Broadcast cancelled.")
                await _show_admin_panel(query.message)
                return

            all_users = await user_db.get_all_users()
            total_users = len(all_users)
            sent_count, failed_count = 0, 0
            
            progress_msg = await response.reply(f"📤 Broadcasting to `{total_users}` users...")

            for i, user in enumerate(all_users):
                try:
                    await response.copy(chat_id=user["user_id"])
                    sent_count += 1
                except (UserIsBlocked, InputUserDeactivated):
                    failed_count += 1
                except Exception:
                    failed_count += 1
                
                if (i + 1) % 20 == 0 or (i + 1) == total_users:
                    await progress_msg.edit_text(
                        f"**📤 Broadcasting Progress**\n"
                        f"✅ Sent: `{sent_count}`\n"
                        f"❌ Failed: `{failed_count}`\n"
                        f"👥 Total: `{total_users}`"
                    )
                await asyncio.sleep(0.1)

            await progress_msg.reply_text("✅ **Broadcast complete!**")

    except asyncio.TimeoutError:
        await query.message.reply("⏰ Timed out. Broadcast cancelled.")
    finally:
        await _show_admin_panel(query.message)
