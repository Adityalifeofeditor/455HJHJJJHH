import logging
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from typing import Dict, Optional

from MUSIC.core.mongo import SettingsDB
from MUSIC.core.processors.file_processor import FileProcessor
import config
from MUSIC import app

logger = logging.getLogger(__name__)

@app.on_message(filters.command("settings"))    
async def show_settings(client: Client, message: Message):
    """Show user settings menu"""
    user_id = message.from_user.id
    
    # Get current settings
    settings = await SettingsDB.get_settings(user_id)
    
    # Format settings for display
    settings_list = app._format_settings_for_display(settings)
    
    text = (
        "⚙️ **User Settings**\n\n"
        "Customize how your files are processed:\n\n"
        f"{settings_list}\n\n"
        "Click the buttons below to configure each setting."
    )
    
    keyboard = app._create_settings_keyboard()
    
    await message.reply(text, reply_markup=keyboard)

async def handle_setting_callback(app, query: CallbackQuery):
    """Handle settings callback queries"""
    user_id = query.from_user.id
    data = query.data
    
    try:
        if data == "setting_main":
            await app.show_settings(query.message)
            await query.answer()
            
        elif data == "setting_compression":
            await app.show_compression_settings(query)
            
        elif data == "setting_upload_type":
            await app.show_upload_type_settings(query)
            
        elif data == "setting_thumbnail":
            await app.show_thumbnail_settings(query)
            
        elif data == "setting_rename":
            await app.show_rename_settings(query)
            
        elif data == "setting_text_mods":
            await app.show_text_mods_settings(query)
            
        elif data == "setting_prefix_suffix":
            await app.show_prefix_suffix_settings(query)
            
        elif data == "setting_caption":
            await app.show_caption_settings(query)
            
        elif data == "setting_audio_track":
            await app.show_audio_track_settings(query)
            
        elif data == "setting_view":
            await app.show_current_settings(query)
            
        elif data == "setting_reset":
            await app.confirm_reset_settings(query)
            
        elif data.startswith("set_compression_"):
            await app.set_compression(query)
            
        elif data.startswith("set_bitrate_"):
            await app.set_bitrate(query)
            
        elif data.startswith("set_upload_"):
            await app.set_upload_type(query)
            
        elif data == "add_thumbnail":
            await app.add_thumbnail(query)
            
        elif data == "view_thumbnail":
            await app.view_thumbnail(query)
            
        elif data == "remove_thumbnail":
            await app.remove_thumbnail(query)
            
        elif data == "add_rename_format":
            await app.add_rename_format(query)
            
        elif data == "reset_rename_format":
            await app.reset_rename_format(query)
            
        elif data == "add_remove_text":
            await app.add_remove_text(query)
            
        elif data == "clear_remove_text":
            await app.clear_remove_text(query)
            
        elif data == "add_replace_text":
            await app.add_replace_text(query)
            
        elif data == "clear_replace_text":
            await app.clear_replace_text(query)
            
        elif data == "add_prefix":
            await app.add_prefix(query)
            
        elif data == "add_suffix":
            await app.add_suffix(query)
            
        elif data == "clear_prefix":
            await app.clear_prefix(query)
            
        elif data == "clear_suffix":
            await app.clear_suffix(query)
            
        elif data == "add_caption_header":
            await app.add_caption_header(query)
            
        elif data == "add_caption_footer":
            await app.add_caption_footer(query)
            
        elif data == "clear_caption_header":
            await app.clear_caption_header(query)
            
        elif data == "clear_caption_footer":
            await app.clear_caption_footer(query)
            
        elif data == "add_audio_track":
            await app.add_audio_track(query)
            
        elif data == "clear_audio_track":
            await app.clear_audio_track(query)
            
        elif data == "confirm_reset":
            await app.reset_settings(query)
            
        elif data == "setting_close":
            await query.message.delete()
            await query.answer("Settings closed")
            
        elif data == "setting_back":
            await app.show_settings(query.message)
            await query.answer()
            
    except Exception as e:
        logger.error(f"Settings callback error: {e}")
        await query.answer("❌ An error occurred", show_alert=True)

def _format_settings_for_display(app, settings: Dict) -> str:
    """Format settings for display"""
    lines = [
        f"**🎵 Compression:** `{'✅ ON' if settings['compression'] else '❌ OFF'}`",
        f"**🎚 Bitrate:** `{settings.get('bitrate', '128k')}`",
        f"**📦 Upload Type:** `{settings['upload_type'].title()}`",
        f"**🖼 Thumbnail:** `{'✅ Set' if settings['thumb_url'] else '❌ Not Set'}`",
        f"**📝 Rename Format:** `{settings['rename_format'][:30]}{'...' if len(settings['rename_format']) > 30 else ''}`",
    ]
    
    # Text modifications
    if settings.get("remove_text"):
        lines.append(f"**🗑 Remove Text:** `{settings['remove_text'][:20]}...`")
    
    if settings.get("replace_text") and settings.get("replace_with"):
        lines.append(f"**🔄 Replace:** `{settings['replace_text']} → {settings['replace_with']}`")
    
    # Prefix/Suffix
    if settings.get("prefix"):
        lines.append(f"**🔤 Prefix:** `{settings['prefix']}`")
    if settings.get("suffix"):
        lines.append(f"**🔣 Suffix:** `{settings['suffix']}`")
    
    # Caption
    if settings.get("caption_header"):
        lines.append(f"**📄 Caption Header:** `{settings['caption_header'][:20]}...`")
    if settings.get("caption_footer"):
        lines.append(f"**📑 Caption Footer:** `{settings['caption_footer'][:20]}...`")
    
    # Audio track
    if settings.get("audio_track"):
        lines.append(f"**🎚 Audio Track:** `{settings['audio_track']}`")
    
    return "\n".join(lines)

def _create_settings_keyboard(app) -> InlineKeyboardMarkup:
    """Create settings keyboard"""
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🎵 Compression", callback_data="setting_compression"),
            InlineKeyboardButton("📦 Upload Type", callback_data="setting_upload_type")
        ],
        [
            InlineKeyboardButton("🖼 Thumbnail", callback_data="setting_thumbnail"),
            InlineKeyboardButton("📝 Rename File", callback_data="setting_rename")
        ],
        [
            InlineKeyboardButton("🔤 Text Modifiers", callback_data="setting_text_mods"),
            InlineKeyboardButton("🔠 Prefix/Suffix", callback_data="setting_prefix_suffix")
        ],
        [
            InlineKeyboardButton("📄 Caption", callback_data="setting_caption"),
            InlineKeyboardButton("🎚 Audio Track", callback_data="setting_audio_track")
        ],
        [
            InlineKeyboardButton("📋 View Settings", callback_data="setting_view"),
            InlineKeyboardButton("🔄 Reset All", callback_data="setting_reset")
        ],
        [InlineKeyboardButton("❌ Close", callback_data="setting_close")]
    ])

async def show_compression_settings(app, query: CallbackQuery):
    """Show compression settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        f"🎵 **Compression Settings**\n\n"
        f"**Current:** `{'✅ ON' if settings['compression'] else '❌ OFF'}`\n"
        f"**Bitrate:** `{settings.get('bitrate', '128k')}`\n\n"
        "**What it does:**\n"
        "• ✅ ON: Audio files will be compressed to reduce size\n"
        "• ❌ OFF: Files will be sent without compression\n\n"
        "**Available Bitrates:** 64k, 128k, 192k, 256k, 320k\n"
        "**Note:** Higher bitrate = better quality = larger file size"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("✅ Enable", callback_data="set_compression_true"),
            InlineKeyboardButton("❌ Disable", callback_data="set_compression_false")
        ],
        [
            InlineKeyboardButton("64k", callback_data="set_bitrate_64k"),
            InlineKeyboardButton("128k", callback_data="set_bitrate_128k"),
            InlineKeyboardButton("192k", callback_data="set_bitrate_192k")
        ],
        [
            InlineKeyboardButton("256k", callback_data="set_bitrate_256k"),
            InlineKeyboardButton("320k", callback_data="set_bitrate_320k")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_upload_type_settings(app, query: CallbackQuery):
    """Show upload type settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        f"📦 **Upload Type Settings**\n\n"
        f"**Current:** `{settings['upload_type'].title()}`\n\n"
        "**Options:**\n"
        "• 🎵 Audio: Send as audio file (recommended)\n"
        "• 🎤 Voice: Send as voice message\n"
        "• 📄 Document: Send as document file\n\n"
        "**Note:** Voice messages are limited to 2MB on Telegram."
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🎵 Audio", callback_data="set_upload_audio"),
            InlineKeyboardButton("🎤 Voice", callback_data="set_upload_voice"),
            InlineKeyboardButton("📄 Document", callback_data="set_upload_document")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_thumbnail_settings(app, query: CallbackQuery):
    """Show thumbnail settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "🖼 **Thumbnail Settings**\n\n"
        f"**Current:** `{settings['thumb_url'] or 'Not Set'}`\n\n"
        "**What it does:**\n"
        "• Sets a custom thumbnail for your uploaded files\n"
        "• Must be a direct image URL (JPG/PNG)\n\n"
        "**Examples:**\n"
        "• `https://example.com/image.jpg`\n"
        "• `https://i.imgur.com/xyz123.jpg`"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("➕ Add", callback_data="add_thumbnail"),
            InlineKeyboardButton("👁 View", callback_data="view_thumbnail")
        ],
        [
            InlineKeyboardButton("🗑 Remove", callback_data="remove_thumbnail"),
            InlineKeyboardButton("🔙 Back", callback_data="setting_back")
        ]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_rename_settings(app, query: CallbackQuery):
    """Show rename settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "📝 **Rename File Settings**\n\n"
        f"**Current Format:** `{settings['rename_format']}`\n\n"
        "**What it does:**\n"
        "• Renames files before uploading\n"
        "• Use `{original}` for original filename\n"
        "• Add custom text before/after\n\n"
        "**Examples:**\n"
        "• `MyAudio_{original}`\n"
        "• `{original}_converted`\n"
        "• `Custom_Name.mp3`"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📝 Set Format", callback_data="add_rename_format"),
            InlineKeyboardButton("🔄 Reset", callback_data="reset_rename_format")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_text_mods_settings(app, query: CallbackQuery):
    """Show text modification settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "🔤 **Text Modification Settings**\n\n"
        f"**Remove Text:** `{settings['remove_text'] or 'Not Set'}`\n"
        f"**Replace Text:** `{settings['replace_text'] or 'Not Set'} → {settings['replace_with'] or 'Not Set'}`\n\n"
        "**What it does:**\n"
        "• Remove: Deletes text from filenames and captions\n"
        "• Replace: Replaces text in filenames and captions\n\n"
        "**Examples:**\n"
        "• Remove: `[Official]`\n"
        "• Replace: `old` → `new`"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🗑 Remove Text", callback_data="add_remove_text"),
            InlineKeyboardButton("🔄 Replace Text", callback_data="add_replace_text")
        ],
        [
            InlineKeyboardButton("🗑 Clear Remove", callback_data="clear_remove_text"),
            InlineKeyboardButton("🔄 Clear Replace", callback_data="clear_replace_text")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_prefix_suffix_settings(app, query: CallbackQuery):
    """Show prefix/suffix settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "🔠 **Prefix & Suffix Settings**\n\n"
        f"**Prefix:** `{settings['prefix'] or 'None'}`\n"
        f"**Suffix:** `{settings['suffix'] or 'None'}`\n\n"
        "**What it does:**\n"
        "• Prefix: Adds text to beginning of filename\n"
        "• Suffix: Adds text to end of filename (before extension)\n\n"
        "**Examples:**\n"
        "• Prefix: `PRE_` → `PRE_filename.mp3`\n"
        "• Suffix: `_SUF` → `filename_SUF.mp3`"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔤 Add Prefix", callback_data="add_prefix"),
            InlineKeyboardButton("🔣 Add Suffix", callback_data="add_suffix")
        ],
        [
            InlineKeyboardButton("🗑 Clear Prefix", callback_data="clear_prefix"),
            InlineKeyboardButton("🗑 Clear Suffix", callback_data="clear_suffix")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_caption_settings(app, query: CallbackQuery):
    """Show caption settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "📄 **Caption Settings**\n\n"
        f"**Header:** `{settings['caption_header'][:30] + '...' if len(settings['caption_header']) > 30 else settings['caption_header'] or 'None'}`\n"
        f"**Footer:** `{settings['caption_footer'][:30] + '...' if len(settings['caption_footer']) > 30 else settings['caption_footer'] or 'None'}`\n\n"
        "**What it does:**\n"
        "• Header: Text added at top of caption\n"
        "• Footer: Text added at bottom of caption\n\n"
        "**Examples:**\n"
        "• Header: `🎵 Music Bot`\n"
        "• Footer: `Converted by @AudioBot`"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📄 Add Header", callback_data="add_caption_header"),
            InlineKeyboardButton("📑 Add Footer", callback_data="add_caption_footer")
        ],
        [
            InlineKeyboardButton("🗑 Clear Header", callback_data="clear_caption_header"),
            InlineKeyboardButton("🗑 Clear Footer", callback_data="clear_caption_footer")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_audio_track_settings(app, query: CallbackQuery):
    """Show audio track settings"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "🎚 **Audio Track Settings**\n\n"
        f"**Current:** `{settings['audio_track'] or 'Not Set'}`\n\n"
        "**What it does:**\n"
        "• Adds track number to audio metadata\n"
        "• Useful for organizing albums/playlists\n\n"
        "**Examples:**\n"
        "• `1/10` for track 1 of 10\n"
        "• `03` for track 3\n"
        "• `A1` for side A track 1"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🎚 Add Track", callback_data="add_audio_track"),
            InlineKeyboardButton("🗑 Clear", callback_data="clear_audio_track")
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="setting_back")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def show_current_settings(app, query: CallbackQuery):
    """Show current settings in detail"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    text = (
        "📋 **Current Settings**\n\n"
        f"**🎵 Compression:** `{'✅ ON' if settings['compression'] else '❌ OFF'}`\n"
        f"**🎚 Bitrate:** `{settings.get('bitrate', '128k')}`\n"
        f"**📦 Upload Type:** `{settings['upload_type'].title()}`\n"
        f"**🖼 Thumbnail:** `{settings['thumb_url'] or 'Not Set'}`\n"
        f"**📝 Rename Format:** `{settings['rename_format']}`\n"
        f"**🗑 Remove Text:** `{settings['remove_text'] or 'Not Set'}`\n"
        f"**🔄 Replace Text:** `{settings['replace_text']} → {settings['replace_with']}`\n"
        f"**🔤 Prefix:** `{settings['prefix'] or 'None'}`\n"
        f"**🔣 Suffix:** `{settings['suffix'] or 'None'}`\n"
        f"**📄 Caption Header:** `{settings['caption_header'] or 'None'}`\n"
        f"**📑 Caption Footer:** `{settings['caption_footer'] or 'None'}`\n"
        f"**🎚 Audio Track:** `{settings['audio_track'] or 'None'}`\n\n"
        "Use the buttons below to modify settings."
    )
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("⚙️ Edit Settings", callback_data="setting_back")],
        [InlineKeyboardButton("❌ Close", callback_data="setting_close")]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def confirm_reset_settings(app, query: CallbackQuery):
    """Confirm reset settings"""
    text = (
        "🔄 **Reset All Settings**\n\n"
        "⚠️ **Warning:** This will reset ALL your settings to default values!\n\n"
        "**Default Values:**\n"
        "• Compression: ✅ ON\n"
        "• Bitrate: 128k\n"
        "• Upload Type: Audio\n"
        "• Thumbnail: Not Set\n"
        "• Rename Format: {original}\n"
        "• All text modifications: Cleared\n\n"
        "Are you sure you want to continue?"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("✅ Yes, Reset", callback_data="confirm_reset"),
            InlineKeyboardButton("❌ No, Cancel", callback_data="setting_back")
        ]
    ])
    
    await query.message.edit_text(text, reply_markup=keyboard)

async def set_compression(app, query: CallbackQuery):
    """Set compression setting"""
    user_id = query.from_user.id
    value = query.data.split("_")[-1] == "true"
    
    await SettingsDB.update_settings(user_id, {"compression": value})
    await query.answer(f"Compression {'enabled' if value else 'disabled'}!")
    await app.show_compression_settings(query)

async def set_bitrate(app, query: CallbackQuery):
    """Set bitrate setting"""
    user_id = query.from_user.id
    bitrate = query.data.split("_")[-1]
    
    await SettingsDB.update_settings(user_id, {"bitrate": bitrate})
    await query.answer(f"Bitrate set to {bitrate}!")
    await app.show_compression_settings(query)

async def set_upload_type(app, query: CallbackQuery):
    """Set upload type"""
    user_id = query.from_user.id
    upload_type = query.data.split("_")[-1]
    
    await SettingsDB.update_settings(user_id, {"upload_type": upload_type})
    await query.answer(f"Upload type set to {upload_type}!")
    await app.show_upload_type_settings(query)

async def add_thumbnail(app, query: CallbackQuery):
    """Add thumbnail URL"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "🖼 **Set Thumbnail URL**\n\n"
        "Please send me a direct image URL (JPG/PNG):\n\n"
        "**Example:**\n"
        "`https://example.com/image.jpg`\n"
        "`https://i.imgur.com/xyz123.jpg`\n\n"
        "⚠️ **Note:** URL must be direct link to image file.",
        timeout=300
    )
    
    if response and response.text:
        thumb_url = response.text.strip()
        
        # Basic URL validation
        if thumb_url.startswith(("http://", "https://")):
            user_id = query.from_user.id
            await SettingsDB.update_settings(user_id, {"thumb_url": thumb_url})
            await response.reply(f"✅ Thumbnail URL set to:\n`{thumb_url}`")
        else:
            await response.reply("❌ Invalid URL! Please send a valid HTTP/HTTPS URL.")

async def view_thumbnail(app, query: CallbackQuery):
    """View current thumbnail"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    thumb_url = settings.get("thumb_url", "")
    
    if thumb_url:
        try:
            await app.app.send_photo(
                query.message.chat.id,
                thumb_url,
                caption="🖼 **Your Current Thumbnail**"
            )
        except Exception as e:
            await query.message.reply(f"❌ Failed to load thumbnail: {e}")
    else:
        await query.answer("😜 You haven't set any thumbnail.", show_alert=True)

async def remove_thumbnail(app, query: CallbackQuery):
    """Remove thumbnail"""
    user_id = query.from_user.id
    settings = await SettingsDB.get_settings(user_id)
    
    if settings.get("thumb_url"):
        await SettingsDB.update_settings(user_id, {"thumb_url": ""})
        await query.answer("✅ Your thumbnail has been removed.", show_alert=True)
        await app.show_thumbnail_settings(query)
    else:
        await query.answer("😜 You haven't set any thumbnail.", show_alert=True)

async def add_rename_format(app, query: CallbackQuery):
    """Add rename format"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "📝 **Set Rename Format**\n\n"
        "Please send me the new rename format:\n\n"
        "**Variables:**\n"
        "• `{original}` - Original filename\n\n"
        "**Examples:**\n"
        "• `MyAudio_{original}`\n"
        "• `{original}_converted`\n"
        "• `Custom_Name.mp3`\n\n"
        "**Note:** Don't forget to include file extension!",
        timeout=300
    )
    
    if response and response.text:
        rename_format = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"rename_format": rename_format})
        await response.reply(f"✅ Rename format set to:\n`{rename_format}`")

async def reset_rename_format(app, query: CallbackQuery):
    """Reset rename format to default"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"rename_format": "{original}"})
    await query.answer("✅ Rename format reset to default!")
    await app.show_rename_settings(query)

async def add_remove_text(app, query: CallbackQuery):
    """Add text to remove"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "🗑 **Set Text to Remove**\n\n"
        "Please send me the text to remove from filenames:\n\n"
        "**Example:**\n"
        "• Text: `[Official]`\n"
        "• Result: `[Official] Song.mp3` → `Song.mp3`\n\n"
        "**Note:** This text will be removed from both filename and caption.",
        timeout=300
    )
    
    if response and response.text:
        remove_text = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"remove_text": remove_text})
        await response.reply(f"✅ Text to remove set to:\n`{remove_text}`")

async def clear_remove_text(app, query: CallbackQuery):
    """Clear remove text"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"remove_text": ""})
    await query.answer("✅ Remove text cleared!")
    await app.show_text_mods_settings(query)

async def add_replace_text(app, query: CallbackQuery):
    """Add text replacement"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "🔄 **Set Text Replacement**\n\n"
        "Please send me the text to replace and the replacement text,\n"
        "separated by a comma:\n\n"
        "**Format:** `old_text, new_text`\n\n"
        "**Example:**\n"
        "`old, new`\n"
        "Result: `old_song.mp3` → `new_song.mp3`\n\n"
        "**Note:** Leave new_text empty to just remove the text.",
        timeout=300
    )
    
    if response and response.text:
        text = response.text.strip()
        if "," in text:
            replace_text, replace_with = [t.strip() for t in text.split(",", 1)]
            user_id = query.from_user.id
            await SettingsDB.update_settings(user_id, {
                "replace_text": replace_text,
                "replace_with": replace_with
            })
            await response.reply(f"✅ Replacement set:\n`{replace_text}` → `{replace_with}`")
        else:
            await response.reply("❌ Invalid format! Please use: `old_text, new_text`")

async def clear_replace_text(app, query: CallbackQuery):
    """Clear text replacement"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {
        "replace_text": "",
        "replace_with": ""
    })
    await query.answer("✅ Replacement cleared!")
    await app.show_text_mods_settings(query)

async def add_prefix(app, query: CallbackQuery):
    """Add prefix"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "🔤 **Set Prefix**\n\n"
        "Please send me the prefix text to add to filenames:\n\n"
        "**Example:**\n"
        "• Prefix: `PRE_`\n"
        "• Result: `PRE_filename.mp3`\n\n"
        "**Note:** This will be added to the beginning of the filename.",
        timeout=300
    )
    
    if response and response.text:
        prefix = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"prefix": prefix})
        await response.reply(f"✅ Prefix set to:\n`{prefix}`")

async def add_suffix(app, query: CallbackQuery):
    """Add suffix"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "🔣 **Set Suffix**\n\n"
        "Please send me the suffix text to add to filenames:\n\n"
        "**Example:**\n"
        "• Suffix: `_SUF`\n"
        "• Result: `filename_SUF.mp3`\n\n"
        "**Note:** This will be added to the end of the filename (before extension).",
        timeout=300
    )
    
    if response and response.text:
        suffix = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"suffix": suffix})
        await response.reply(f"✅ Suffix set to:\n`{suffix}`")

async def clear_prefix(app, query: CallbackQuery):
    """Clear prefix"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"prefix": ""})
    await query.answer("✅ Prefix cleared!")
    await app.show_prefix_suffix_settings(query)

async def clear_suffix(app, query: CallbackQuery):
    """Clear suffix"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"suffix": ""})
    await query.answer("✅ Suffix cleared!")
    await app.show_prefix_suffix_settings(query)

async def add_caption_header(app, query: CallbackQuery):
    """Add caption header"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "📄 **Set Caption Header**\n\n"
        "Please send me the header text for captions:\n\n"
        "**Example:**\n"
        "• Header: `🎵 Music Bot`\n"
        "• Result: Header appears at top of caption\n\n"
        "**Note:** Use \\n for new lines.",
        timeout=300
    )
    
    if response and response.text:
        header = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"caption_header": header})
        await response.reply(f"✅ Caption header set to:\n`{header}`")

async def add_caption_footer(app, query: CallbackQuery):
    """Add caption footer"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "📑 **Set Caption Footer**\n\n"
        "Please send me the footer text for captions:\n\n"
        "**Example:**\n"
        "• Footer: `Converted by @AudioBot`\n"
        "• Result: Footer appears at bottom of caption\n\n"
        "**Note:** Use \\n for new lines.",
        timeout=300
    )
    
    if response and response.text:
        footer = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"caption_footer": footer})
        await response.reply(f"✅ Caption footer set to:\n`{footer}`")

async def clear_caption_header(app, query: CallbackQuery):
    """Clear caption header"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"caption_header": ""})
    await query.answer("✅ Header cleared!")
    await app.show_caption_settings(query)

async def clear_caption_footer(app, query: CallbackQuery):
    """Clear caption footer"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"caption_footer": ""})
    await query.answer("✅ Footer cleared!")
    await app.show_caption_settings(query)

async def add_audio_track(app, query: CallbackQuery):
    """Add audio track number"""
    await query.message.delete()
    
    response = await app.app.ask(
        query.message.chat.id,
        "🎚 **Set Audio Track**\n\n"
        "Please send me the audio track number:\n\n"
        "**Examples:**\n"
        "• `1/10` for track 1 of 10\n"
        "• `03` for track 3\n"
        "• `A1` for side A track 1\n"
        "• Leave empty to clear",
        timeout=300
    )
    
    if response and response.text:
        audio_track = response.text.strip()
        user_id = query.from_user.id
        await SettingsDB.update_settings(user_id, {"audio_track": audio_track})
        await response.reply(f"✅ Audio track set to:\n`{audio_track}`")

async def clear_audio_track(app, query: CallbackQuery):
    """Clear audio track"""
    user_id = query.from_user.id
    await SettingsDB.update_settings(user_id, {"audio_track": ""})
    await query.answer("✅ Audio track cleared!")
    await app.show_audio_track_settings(query)

async def reset_settings(app, query: CallbackQuery):
    """Reset all settings to default"""
    user_id = query.from_user.id
    
    default_settings = SettingsDB.get_default_settings(user_id)
    # Keep user_id from original
    default_settings["user_id"] = user_id
    
    await SettingsDB.update_settings(user_id, default_settings)
    await query.answer("✅ All settings have been reset to default!")
    await app.show_settings(query.message)

