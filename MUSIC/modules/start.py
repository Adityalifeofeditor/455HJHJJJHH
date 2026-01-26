import logging
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

from MUSIC import app
from MUSIC.core.mongo import user_db
from config import OWNER_ID

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Bot Welcome and Help ---

@app.on_message(filters.command(["start", "help"]))
async def start_and_help_command(client: Client, message: Message):
    """
    Handles the /start and /help commands, welcoming the user and providing guidance.
    """
    user_id = message.from_user.id
    username = message.from_user.username
    
    # Register the user in the database if they are new
    if not await user_db.get_user(user_id):
        await user_db.create_user(user_id, username)
        logger.info(f"New user started the bot: {username} ({user_id})")

    welcome_text = (
        "🎧 **Welcome to the Audio Queue Bot!**\n\n"
        "I can process your audio files one by one in a dedicated queue. Just send me an audio file or document to get started!\n\n"
        "**Key Features:**\n"
        "✅ **Personal Queue:** Every user gets their own file processing queue.\n"
        "✅ **Custom Settings:** Tailor compression, filenames, and more with the `/settings` command.\n"
        "✅ **Real-time Stats:** Use `/queue` to see the status of your files.\n\n"
        "Use the buttons below to navigate the bot."
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("⚙️ My Settings", callback_data="settings_main"),
            InlineKeyboardButton("📋 My Queue", callback_data="queue_view")
        ],
        [
            InlineKeyboardButton("❓ Help & Commands", callback_data="help_commands"),
            InlineKeyboardButton("🧑‍💻 Source Code", url="https://github.com/legendrinda/RestrictionBot") # Assuming this is the source
        ]
    ])
    
    await message.reply(welcome_text, reply_markup=keyboard)

# Note: The restart command has been removed from this file to consolidate it
# within the admin module, which provides better feedback and logging.
# Admins should use the /admin panel to perform a restart.
