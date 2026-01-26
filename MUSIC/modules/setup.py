import json
import requests
import logging
import platform
from datetime import datetime
from config import BOT_TOKEN, OWNER_ID, BOT_OWNER_ID  # 🚀 Ensure these are defined in config.py

logger = logging.getLogger(__name__)  # 📝 Production-ready logger

# 🚀 Notify Owner on Bot Restart/Startup (HTTP fallback for reliability)
def bot_notify_owner():
    """
    ✅ Notify owner on bot restart with system info.
    Uses Telegram API directly - no Client dependency, works even if pyrogram fails.
    """
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={
                "chat_id": OWNER_ID,
                "parse_mode": "Markdown",
                "disable_web_page_preview": True,
                "text": (
                    "✅ **Audio Queue Bot Started Successfully!** 🟢\n\n"
                    f"📅 **Timestamp:** `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`\n"
                    f"🐍 **Python:** `{platform.python_version()}`\n"
                    f"🖥️ **System:** `{platform.system()} {platform.release()}`\n\n"
                    f"⚙️ **Features Ready:**\n"
                    f"   • Queue Management (FIFO)\n"
                    f"   • User Settings Panel\n"
                    f"   • Admin Controls 👑\n"
                    f"   • Stealth Logging Enabled\n\n"
                    f"🔥 **Location:** Hyderabad, TG (Deployed)"
                )
            },
            timeout=10,  # ⏱️ Anti-timeout
            headers={"User-Agent": "AudioQueueBot/1.0"}  # 🛡️ Anti-block
        )
        logger.info("✅ Owner notification sent successfully.")
    except requests.exceptions.RequestException as e:
        logger.error(f"❌ Owner notification failed (network): {e}")
    except Exception as e:
        logger.error(f"❌ Owner notification failed: {e}", exc_info=True)

# ⚙️ Set Bot Commands (General + Owner scopes via Telegram API)
def bot_set_commands():
    """
    🔧 Set /commands menu:
    • GENERAL: All users (start, settings, queue, cancel)
    • OWNER: Extra admin commands (admin + more)
    No pyrogram dependency - pure HTTP for production stability.
    """
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/setMyCommands"
    
    # 📋 General Commands (All Users) - Small caps emojis for UX
    general_commands = [
        {"command": "start", "description": "🚀 start bot & get help"},
        {"command": "settings", "description": "⚙️ configure personal settings"},
        {"command": "queue", "description": "📋 view your file queue"},
        {"command": "cancel", "description": "❌ clear your queue"},
    ]
    
    # 👑 Owner Commands (Extended list)
    owner_commands = general_commands + [
        {"command": "admin", "description": "👑 access admin control panel"},
        {"command": "stats", "description": "📊 view bot statistics"},
        {"command": "broadcast", "description": "📢 broadcast to users"},
        {"command": "logs", "description": "📝 check bot logs"},
        {"command": "restart", "description": "🔄 restart bot safely"},
    ]
    
    try:
        # 🌐 Set General Commands (Default Scope)
        requests.post(url, json={
            "commands": general_commands,
            "scope": {"type": "default"},
            "language_code": "en"
        }, timeout=10)
        logger.info("✅ General commands set (default scope)")
        
        # 👤 Set Owner Commands (Chat Scope) - Use BOT_OWNER_ID for precision
        if BOT_OWNER_ID:
            requests.post(url, json={
                "commands": owner_commands,
                "scope": {"type": "chat", "chat_id": BOT_OWNER_ID},
                "language_code": "en"
            }, timeout=10)
            logger.info(f"✅ Owner commands set (chat_id: {BOT_OWNER_ID})")
        else:
            logger.warning("⚠️ BOT_OWNER_ID missing - owner commands skipped")
            
    except requests.exceptions.RequestException as e:
        logger.error(f"❌ Failed to set commands (network): {e}")
    except Exception as e:
        logger.error(f"❌ Failed to set commands: {e}", exc_info=True)

# 🎯 Usage in bot.py (Call on startup)
"""
In your main bot.py:

async def main():
    bot_notify_owner()      # 🚀 Instant owner alert (sync, no await needed)
    bot_set_commands()      # ⚙️ Set /menu instantly
    # Then app.start()...

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
"""
