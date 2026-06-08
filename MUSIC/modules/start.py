from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from MUSIC import app
from MUSIC.core.mongo import UserDB
import sys, os
from config import OWNER_ID

@app.on_message(filters.command("start"))
async def start_command(client: Client, message: Message):
    """Handle /start command"""
    user_id = message.from_user.id
    username = message.from_user.username
    
    # Create or update user
    await UserDB.create_user(user_id, username)

    welcome_text = (
        "🎵 **Audio Queue Bot**\n\n"
        "📥 Send me audio files or documents\n"
        "🔧 I'll process them with your settings\n"
        "📊 Each user has their own queue\n"
        "🔄 Files processed one by one\n\n"
        "**Commands:**\n"
        "• /settings - Customize processing settings\n"
        "• /stats - Show bot statistics\n"
        "• /cancel - Cancel current queue\n"
        "• /queue - Show your queue status\n"
        "• /help - Show help information\n\n"
        "**Features:**\n"
        "✅ Audio feature extraction\n"
        "✅ Custom compression settings\n"
        "✅ File renaming & formatting\n"
        "✅ Custom thumbnails\n"
        "✅ Progress tracking\n"
        "✅ Queue management\n"
        "✅ Admin panel for bot management"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("⚙️ Settings", callback_data="setting_main"),
            InlineKeyboardButton("📊 Stats", callback_data="user_stats")
        ],
        [
            InlineKeyboardButton("❓ Help", callback_data="help_main"),
            InlineKeyboardButton("📋 Queue", callback_data="view_queue")
        ]
    ])
    
    await message.reply(welcome_text, reply_markup=keyboard)

@app.on_message(filters.command("restart") & filters.user(OWNER_ID))
async def update(_, message):
    await message.reply_text("Restarting bot now... ")
    os.execl(sys.executable, sys.executable, "-m", "MUSIC")
