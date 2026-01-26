import logging
import platform
from datetime import datetime
from pyrogram import Client
from pyrogram.types import BotCommand, BotCommandScopeDefault, BotCommandScopeChat

from config import OWNER_ID

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Bot Commands Definition ---

# Define the commands available to all users
GENERAL_COMMANDS = [
    BotCommand("start", "🚀 Start the bot & get help"),
    BotCommand("settings", "⚙️ Configure your personal settings"),
    BotCommand("queue", "📋 View your file queue"),
    BotCommand("cancel", "❌ Clear your queue"),
]

# Define the extended list of commands for admins
ADMIN_COMMANDS = GENERAL_COMMANDS + [
    BotCommand("admin", "👑 Access the admin control panel"),
]

# --- Main Setup Function ---

async def setup_bot(app: Client):
    """
    This function is called on bot startup to perform essential setup tasks:
    1. Set the bot's commands for different user scopes (default and admin).
    2. Send a notification to the bot owner confirming the bot has started.
    """
    try:
        # Set the general commands for all users
        await app.set_bot_commands(GENERAL_COMMANDS, scope=BotCommandScopeDefault())

        # Set the extended command list for the bot owner
        if OWNER_ID:
            await app.set_bot_commands(ADMIN_COMMANDS, scope=BotCommandScopeChat(chat_id=OWNER_ID))

        logger.info("Successfully set bot commands.")

    except Exception as e:
        logger.error(f"Failed to set bot commands due to an error: {e}", exc_info=True)

    try:
        # Send a startup notification message to the owner
        if OWNER_ID:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            python_version = platform.python_version()
            system_info = f"{platform.system()} {platform.release()}"

            startup_message = (
                "✅ **Bot has successfully started!**\n\n"
                f"**Timestamp:** `{timestamp}`\n"
                f"**Python Version:** `{python_version}`\n"
                f"**System:** `{system_info}`"
            )
            await app.send_message(OWNER_ID, startup_message)
            logger.info(f"Startup notification sent to owner ({OWNER_ID}).")

    except Exception as e:
        logger.error(f"Failed to send startup notification to the owner: {e}", exc_info=True)
