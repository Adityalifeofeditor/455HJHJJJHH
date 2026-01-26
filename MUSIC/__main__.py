import asyncio
import logging
import importlib
from pyrogram import idle

from MUSIC import app
from MUSIC.modules import ALL_MODULES
from MUSIC.modules.setup import setup_bot
from MUSIC.core.mongo.db_connection import connect_to_mongo

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# --- Main Startup Sequence ---
async def main():
    """
    The main entry point for the bot.
    This function handles the complete startup sequence:
    1. Connect to the MongoDB database.
    2. Start the Pyrogram client.
    3. Import all application modules.
    4. Run the post-start setup tasks (setting commands, notifying owner).
    5. Wait for the bot to be stopped.
    """
    logger.info("="*30)
    logger.info("🚀 STARTING BOT 🚀")
    logger.info("="*30)

    # 1. Connect to the database
    await connect_to_mongo()

    # 2. Start the Pyrogram client
    logger.info("Starting Pyrogram client...")
    await app.start()
    logger.info("✅ Pyrogram client started.")

    # 3. Import all modules
    logger.info("Importing modules...")
    for module in ALL_MODULES:
        try:
            importlib.import_module(f"MUSIC.modules.{module}")
        except Exception as e:
            logger.error(f"❌ Failed to import module {module}: {e}", exc_info=True)
    logger.info("✅ All modules imported.")

    # 4. Run post-start setup
    logger.info("Running post-start setup...")
    await setup_bot(app)
    logger.info("✅ Post-start setup complete.")

    logger.info("="*30)
    logger.info("🤖 Bot is now online and ready! 🤖")
    logger.info("="*30)

    # 5. Wait for the bot to be stopped
    await idle()

    # --- Shutdown Sequence ---
    logger.info("="*30)
    logger.info("🔴 SHUTTING DOWN BOT 🔴")
    logger.info("="*30)
    await app.stop()
    logger.info("✅ Bot has been stopped.")

if __name__ == "__main__":
    try:
        asyncio.get_event_loop().run_until_complete(main())
    except (KeyboardInterrupt, SystemExit):
        logger.warning("Bot shutdown initiated.")
    except Exception as e:
        logger.critical(f"❌ A fatal error occurred during bot execution: {e}", exc_info=True)
