import logging
from pyrogram import Client, filters
from pyrogram.types import Message


from MUSIC import app 
logger = logging.getLogger(__name__)


@app.on_message(filters.command("help"))
async def help_command(client: Client, message: Message):
    """Handle /help command"""
    about_text = (
        "🤖 **Audio Queue Bot**\n\n"
        "A powerful audio processing bot with queue management system.\n\n")
    await message.reply(about_text)


@app.on_message(filters.command("ping"))
async def ping_command(client: Client, message: Message):
    """Handle /ping command"""
    import time
    start = time.time()
    msg = await message.reply("🏓 Pong!")
    end = time.time()
    await msg.edit_text(f"🏓 Pong! `{round((end - start) * 1000, 2)}ms`")

@app.on_message(filters.command("about"))
async def about_command(client: Client, message: Message):
    """Handle /about command"""
    about_text = (
        "🤖 **Audio Queue Bot**\n\n"
        "A powerful audio processing bot with queue management system.\n\n"
        "**Features:**\n"
        "• Audio compression with multiple bitrates\n"
        "• Feature extraction and analysis\n"
        "• Custom filename formatting\n"
        "• Queue system with progress tracking\n"
        "• User settings management\n"
        "• Admin panel for bot management\n\n"
        "**Developer:** @Unknown\n"
        "**Version:** 2.0.0\n"
        "**Framework:** Pyrogram\n"
        "**Database:** MongoDB\n\n"
        "Open source bot for audio processing needs."
    )
    
    await message.reply(about_text)
