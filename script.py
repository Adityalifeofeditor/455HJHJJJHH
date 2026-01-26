# Text templates for the bot

class Messages:
    """All bot messages"""

    # Welcome messages
    WELCOME = (
        "🎵 **Welcome to Audio Queue Bot!**\n\n"
        "I can help you process audio files with various features.\n\n"
        "**Main Features:**\n"
        "• Audio compression with multiple bitrates\n"
        "• File renaming and formatting\n"
        "• Custom thumbnails\n"
        "• Queue system\n"
        "• Audio feature extraction\n\n"
        "Use /help to see all commands."
    )

    # Queue messages
    QUEUE_EMPTY = "📭 **Your queue is empty**\n\nSend me files to add them to your queue!"
    QUEUE_CANCELLED = "✅ **Queue Cancelled**\n\nAll pending files have been removed."
    QUEUE_PROCESSING = "🔄 **Processing in Progress**\n\nYour files are being processed."

    # File processing
    FILE_ADDED = (
        "✅ **Added to Queue**\n\n"
        "📄 **File:** `{filename}`\n"
        "📊 **Size:** `{size}`\n"
        "📋 **Position:** `{position}`\n"
        "⚙️ **Settings:** {compression} | {upload_type}\n"
        "⏳ **Estimated Wait:** ~{wait_time} minutes"
    )

    # Settings
    SETTINGS_MAIN = (
        "⚙️ **User Settings**\n\n"
        "Customize how your files are processed:\n\n"
        "{settings_list}\n\n"
        "Click the buttons below to configure each setting."
    )

    # Admin
    ADMIN_PANEL = (
        "👑 **Admin Control Panel**\n\n"
        "{stats}\n\n"
        "Select an option below to manage the bot:"
    )

    # Error messages
    ERROR_BANNED = "❌ **You are banned from using this bot!**"
    ERROR_PREMIUM_REQUIRED = (
        "⚠️ **Premium Required**\n\n"
        "Free mode is currently disabled. You need premium to use this bot.\n"
        "Contact the bot owner for premium access."
    )
    ERROR_FILE_TOO_LARGE = "❌ File size too large! Maximum size is 2GB"
    ERROR_INVALID_FILE = "❌ Please send audio files only!"


class Buttons:
    """Button texts"""

    # Main menu
    SETTINGS = "⚙️ Settings"
    STATS = "📊 Stats"
    QUEUE = "📋 Queue"
    HELP = "❓ Help"
    ADMIN = "👑 Admin"

    # Settings
    COMPRESSION = "🎵 Compression"
    UPLOAD_TYPE = "📦 Upload Type"
    THUMBNAIL = "🖼 Thumbnail"
    RENAME = "📝 Rename"
    TEXT_MODS = "🔤 Text Modifiers"
    PREFIX_SUFFIX = "🔠 Prefix/Suffix"
    CAPTION = "📄 Caption"
    AUDIO_TRACK = "🎚 Audio Track"

    # Actions
    CANCEL = "❌ Cancel"
    CONFIRM = "✅ Confirm"
    BACK = "🔙 Back"
    CLOSE = "❌ Close"
    REFRESH = "🔄 Refresh"
    VIEW = "👁 View"
    REMOVE = "🗑 Remove"
    ADD = "➕ Add"
    ENABLE = "✅ Enable"
    DISABLE = "❌ Disable"

    # Queue
    CANCEL_ALL = "🗑 Cancel All"
    CANCEL_CURRENT = "❌ Cancel Current"
    START_OVER = "🔄 Start Over"

    # Admin
    BAN_USER = "🚫 Ban User"
    UNBAN_USER = "✅ Unban User"
    ADD_PREMIUM = "👑 Add Premium"
    REMOVE_PREMIUM = "👤 Remove Premium"
    VIEW_PREMIUM = "📋 View Premium"
    RESTART_BOT = "🔁 Restart Bot"
    LOG_CHANNEL = "📢 Log Channel"
    FREE_MODE = "🌐 Free Mode"
    BROADCAST = "📢 Broadcast"
    SYSTEM_STATS = "📊 System Stats"
