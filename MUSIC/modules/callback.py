import logging
from pyrogram import Client
from pyrogram.types import CallbackQuery
from pyrogram.errors import MessageNotModified

from MUSIC import app
from MUSIC.modules import admin, settings, queue

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# --- Callback Router ---

# A dictionary to map callback data prefixes to their specific handler functions.
# This makes routing clean and easily extensible.
CALLBACK_HANDLERS = {
    "admin": admin.handle_admin_callback,
    "settings": settings.handle_settings_callback,
    "queue": queue.handle_queue_callback,
}

@app.on_callback_query()
async def main_callback_router(client: Client, query: CallbackQuery):
    """
    This is the main router for all callback queries in the bot.
    It determines the appropriate module to handle the callback based on its data prefix.
    """
    try:
        if not query.data:
            await query.answer("This button is unresponsive.", show_alert=True)
            return

        # Extract the prefix (e.g., "admin" from "admin_ban")
        prefix = query.data.split('_')[0]

        # Find the appropriate handler from the router dictionary
        handler = CALLBACK_HANDLERS.get(prefix)

        if handler:
            # Delegate the query to the correct module's handler
            await handler(client, query)
        else:
            await query.answer("❓ This button seems to be outdated or invalid.", show_alert=True)
            logger.warning(f"No handler found for callback prefix '{prefix}' from data: {query.data}")

    except MessageNotModified:
        # Ignore errors caused by clicking a button that doesn't change the message
        pass
    except Exception as e:
        logger.error(f"Error processing callback data '{query.data}': {e}", exc_info=True)
        try:
            await query.answer("❌ An unexpected error occurred. Please try again.", show_alert=True)
        except Exception as alert_e:
            logger.error(f"Failed to send error alert to user: {alert_e}")
