import logging
from pyrogram import Client, filters
from pyrogram.types import (
    Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
)
from pyrogram.errors import UserIsBlocked

from MUSIC import app
from MUSIC.core.mongo import settings_db

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Main Settings Menu ---

@app.on_message(filters.command("settings"))
async def show_settings_command(client: Client, message: Message):
    """Displays the main settings panel."""
    await _show_main_settings_menu(message)

# --- Callback Router ---

async def handle_settings_callback(client: Client, query: CallbackQuery):
    """
    Handles all callbacks related to the settings module.
    This function is the central router for any callback starting with 'settings_'.
    """
    action = query.data.split('_', 1)[1]
    
    # Main menu navigation
    if action == "main":
        await _show_main_settings_menu(query.message)
    elif action == "close":
        await query.message.delete()

    # Sub-menu navigation
    elif action == "compression":
        await _show_compression_menu(query.message)
    elif action == "upload":
        await _show_upload_menu(query.message)
    elif action == "thumb":
        await _show_thumb_menu(query.message)
    elif action == "rename":
        await _show_rename_menu(query.message)
    elif action == "clean":
        await _show_clean_words_menu(query.message)
    elif action == "fix":
        await _show_prefix_suffix_menu(query.message)
    elif action == "caption":
        await _show_caption_menu(query.message)

    # Actions that modify settings
    elif action.startswith("set_"):
        await _handle_set_actions(client, query)

    # Actions that require user input
    elif action.startswith("ask_"):
        await _handle_ask_actions(client, query)

    # Reset actions
    elif action == "reset_confirm":
        await query.message.edit_text(
            "⚠️ **Are you sure?**\nThis will reset all your settings to default.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Yes, Reset", callback_data="settings_set_reset")],
                [InlineKeyboardButton("❌ Cancel", callback_data="settings_main")]
            ])
        )
    
    await query.answer()

# --- Helper Functions for Displaying Menus ---

async def _show_main_settings_menu(message: Message):
    """Displays the main settings menu."""
    user_id = message.chat.id
    settings = await settings_db.get_user_settings(user_id)
    
    display_text = (
        "**🎵 Compression:** `{}`\n"
        "**📦 Upload Type:** `{}`\n"
        "**🖼 Thumbnail:** `{}`\n"
        "**📝 Rename:** `{}`"
    ).format(
        "ON" if settings.get("compression") else "OFF",
        settings.get("upload_type", "audio").title(),
        "Set" if settings.get("thumb_url") else "Not Set",
        "Custom" if settings.get("rename_format") != "{original}" else "Default"
    )
    
    text = f"⚙️ **Your Settings**\n\n{display_text}\n\nSelect a category to configure."

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎵 Compression", callback_data="settings_compression"), InlineKeyboardButton("📦 Upload Type", callback_data="settings_upload")],
        [InlineKeyboardButton("🖼 Thumbnail", callback_data="settings_thumb"), InlineKeyboardButton("📝 Rename", callback_data="settings_rename")],
        [InlineKeyboardButton("🧹 Clean Words", callback_data="settings_clean"), InlineKeyboardButton("🔤 Prefix/Suffix", callback_data="settings_fix")],
        [InlineKeyboardButton("📄 Caption", callback_data="settings_caption")],
        [InlineKeyboardButton("🔄 Reset All", callback_data="settings_reset_confirm")],
        [InlineKeyboardButton("❌ Close", callback_data="settings_close")]
    ])
    
    await message.edit_text(text, reply_markup=keyboard) if message.from_user else await message.reply(text, reply_markup=keyboard)

async def _show_compression_menu(message: Message):
    settings = await settings_db.get_user_settings(message.chat.id)
    text = (f"**🎵 Compression Settings**\n\n"
            f"**Status:** `{'ON' if settings.get('compression') else 'OFF'}`\n"
            f"**Bitrate:** `{settings.get('bitrate', '128k')}`")
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Enable", callback_data="settings_set_compression_true"), InlineKeyboardButton("❌ Disable", callback_data="settings_set_compression_false")],
        [InlineKeyboardButton("128k", callback_data="settings_set_bitrate_128k"), InlineKeyboardButton("192k", callback_data="settings_set_bitrate_192k"), InlineKeyboardButton("320k", callback_data="settings_set_bitrate_320k")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text(text, reply_markup=keyboard)

async def _show_upload_menu(message: Message):
    settings = await settings_db.get_user_settings(message.chat.id)
    text = f"**📦 Upload Type**\n\n**Current:** `{settings.get('upload_type', 'audio').title()}`"
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎵 Audio", callback_data="settings_set_upload_audio"), InlineKeyboardButton("📄 Document", callback_data="settings_set_upload_document")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text(text, reply_markup=keyboard)

async def _show_thumb_menu(message: Message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Set URL", callback_data="settings_ask_thumb"), InlineKeyboardButton("🗑 Remove", callback_data="settings_set_thumb_remove")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text("🖼️ **Thumbnail Settings**\n\nSet or remove a custom thumbnail for your uploads.", reply_markup=keyboard)

async def _show_rename_menu(message: Message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("📝 Set Format", callback_data="settings_ask_rename"), InlineKeyboardButton("🔄 Reset", callback_data="settings_set_rename_default")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text("📝 **Rename Settings**\n\nUse `{original}` as a placeholder for the original filename.", reply_markup=keyboard)

async def _show_clean_words_menu(message: Message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Add Words", callback_data="settings_ask_clean_add"), InlineKeyboardButton("🗑 Clear All", callback_data="settings_set_clean_clear")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text("🧹 **Clean Words**\n\nAdd words to be automatically removed from filenames and captions.", reply_markup=keyboard)

async def _show_prefix_suffix_menu(message: Message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Set Prefix", callback_data="settings_ask_prefix"), InlineKeyboardButton("➕ Set Suffix", callback_data="settings_ask_suffix")],
        [InlineKeyboardButton("🗑 Clear Prefix", callback_data="settings_set_prefix_clear"), InlineKeyboardButton("🗑 Clear Suffix", callback_data="settings_set_suffix_clear")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text("🔤 **Prefix & Suffix**\n\nAdd text to the beginning (prefix) or end (suffix) of filenames.", reply_markup=keyboard)
    
async def _show_caption_menu(message: Message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Set Header", callback_data="settings_ask_caption_header"), InlineKeyboardButton("➕ Set Footer", callback_data="settings_ask_caption_footer")],
        [InlineKeyboardButton("🗑 Clear Header", callback_data="settings_set_caption_header_clear"), InlineKeyboardButton("🗑 Clear Footer", callback_data="settings_set_caption_footer_clear")],
        [InlineKeyboardButton("🔙 Back", callback_data="settings_main")]
    ])
    await message.edit_text("📄 **Caption Settings**\n\nAdd a header or footer to file captions.", reply_markup=keyboard)

# --- Handlers for Setting Values Directly ---

async def _handle_set_actions(client: Client, query: CallbackQuery):
    """Handles callbacks that directly set a value without user input."""
    user_id = query.from_user.id
    parts = query.data.split('_')
    key, value = parts[2], "_".join(parts[3:])

    if key == "compression":
        await settings_db.update_user_settings(user_id, {"compression": value == "true"})
        await _show_compression_menu(query.message)
    elif key == "bitrate":
        await settings_db.update_user_settings(user_id, {"bitrate": value})
        await _show_compression_menu(query.message)
    elif key == "upload":
        await settings_db.update_user_settings(user_id, {"upload_type": value})
        await _show_upload_menu(query.message)
    elif key == "thumb" and value == "remove":
        await settings_db.remove_thumbnail(user_id)
    elif key == "rename" and value == "default":
        await settings_db.update_user_settings(user_id, {"rename_format": "{original}"})
    elif key == "clean" and value == "clear":
        await settings_db.clear_all_clean_words(user_id)
    elif key == "prefix" and value == "clear":
        await settings_db.update_user_settings(user_id, {"prefix": ""})
    elif key == "suffix" and value == "clear":
        await settings_db.update_user_settings(user_id, {"suffix": ""})
    elif key == "caption":
        field = f"caption_{value.split('_')[0]}"
        await settings_db.update_user_settings(user_id, {field: ""})
    elif key == "reset":
        await settings_db.update_user_settings(user_id, get_default_settings(user_id))
        await _show_main_settings_menu(query.message)

# --- Handlers for Getting User Input ---

async def _ask_user_for_input(query: CallbackQuery, prompt: str) -> str:
    """Helper to ask user for text input."""
    try:
        # Using client.listen from Pyrogram Conversation
        await query.message.edit_text(f"**📝 {prompt}**\n\nSend your text below. /cancel to abort.")
        async with app.listen(query.message.chat.id, filters.text, timeout=120) as listener:
            response = await listener
            if response.text == "/cancel":
                await response.reply("✅ Operation cancelled.")
                return None
            return response.text
    except asyncio.TimeoutError:
        await query.message.reply("⏰ Timed out. Please try again.")
        return None
    except Exception as e:
        logger.error(f"Error in _ask_user_for_input: {e}")
        return None

async def _handle_ask_actions(client: Client, query: CallbackQuery):
    """Handles callbacks that require asking the user for input."""
    user_id = query.from_user.id
    action = query.data.split('_', 2)[1]
    
    prompts = {
        "thumb": "Send me the direct URL for the thumbnail image.",
        "rename": "Send me the new rename format. Use `{original}` as a placeholder.",
        "clean": "Send me the words to remove, separated by commas.",
        "prefix": "Send me the prefix to add to filenames.",
        "suffix": "Send me the suffix to add to filenames.",
        "caption": f"Send me the text for the caption {' '.join(query.data.split('_')[2:])}."
    }
    
    prompt = prompts.get(action)
    if not prompt: return

    user_input = await _ask_user_for_input(query, prompt)
    if not user_input:
        await _show_main_settings_menu(query.message)
        return

    if action == "thumb":
        await settings_db.set_thumbnail(user_id, user_input)
    elif action == "rename":
        await settings_db.update_user_settings(user_id, {"rename_format": user_input})
    elif action == "clean":
        words = [w.strip() for w in user_input.split(',')]
        await settings_db.add_clean_words(user_id, words)
    elif action == "prefix":
        await settings_db.update_user_settings(user_id, {"prefix": user_input})
    elif action == "suffix":
        await settings_db.update_user_settings(user_id, {"suffix": user_input})
    elif action == "caption":
        field = f"caption_{query.data.split('_')[2]}"
        await settings_db.update_user_settings(user_id, {field: user_input})

    await query.message.reply(f"✅ Settings updated!")
    await _show_main_settings_menu(query.message)
