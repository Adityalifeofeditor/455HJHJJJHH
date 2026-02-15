import logging
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from typing import List, Dict

from MUSIC.core.mongo import AdminDB, UserDB
from MUSIC.core.utils import format_uptime, human_readable_size, format_timestamp
from MUSIC.core.extractor import AudioFeatureExtractor
import config
import psutil
import platform
import asyncio
import os
import sys

logger = logging.getLogger(__name__)

class AdminHandler:
    """Admin command handlers"""
    
    def __init__(self, app: Client):
        self.app = app
        
    async def show_admin_panel(self, message: Message):
        """Show admin panel"""
        if not await self.is_admin(message.from_user.id):
            await message.reply("❌ **Access Denied!**\nThis command is for administrators only.")
            return
        
        # Get system stats
        stats = await self.get_system_stats()
        
        # Get admin settings
        admin_settings = await AdminDB.get_admin_settings()
        free_mode = admin_settings.get("free_mode", True)
        
        stats_text = (
            f"**📊 System Status:**\n"
            f"• 🤖 Uptime: `{format_uptime(int(stats['uptime'])) if stats else 'N/A'}`\n"
            f"• 🖥 CPU: `{stats['cpu']:.1f}%` | 🧮 RAM: `{stats['memory']:.1f}%`\n"
            f"• 👥 Users: `{stats['total_users']}` | 📁 Queue: `{stats['total_queued']}`\n"
            f"• 👑 Premium: `{stats['total_premium']}` | 🚫 Banned: `{stats['total_banned']}`\n\n"
            f"**⚙️ Bot Settings:**\n"
            f"• 🌐 Free Mode: `{'✅ ON' if free_mode else '❌ OFF'}`\n"
        )
        
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("🚫 Ban User", callback_data="admin_ban"),
                InlineKeyboardButton("✅ Unban User", callback_data="admin_unban")
            ],
            [
                InlineKeyboardButton("👑 Add Premium", callback_data="admin_add_premium"),
                InlineKeyboardButton("👤 Remove Premium", callback_data="admin_remove_premium")
            ],
            [
                InlineKeyboardButton("📋 View Premium", callback_data="admin_view_premium"),
                InlineKeyboardButton("📢 Broadcast", callback_data="admin_broadcast")
            ],
            [
                InlineKeyboardButton("📢 Log Channel", callback_data="admin_log_channel"),
                InlineKeyboardButton("🌐 Free Mode", callback_data="admin_free_mode")
            ],
            [
                InlineKeyboardButton("📊 Detailed Stats", callback_data="admin_detailed_stats"),
                InlineKeyboardButton("🔁 Restart Bot", callback_data="admin_restart")
            ],
            [InlineKeyboardButton("❌ Close", callback_data="admin_close")]
        ])
        
        await message.reply(
            f"👑 **Admin Control Panel**\n\n{stats_text}\n"
            "Select an option below to manage the bot:",
            reply_markup=keyboard
        )
    
    async def ban_user(self, message: Message, user_id: int):
        """Ban a user"""
        admin_id = message.from_user.id
        
        # Get user info
        user = await UserDB.get_user(user_id)
        if not user:
            await message.reply(f"❌ User `{user_id}` not found.")
            return
        
        if user.get("is_banned"):
            await message.reply(f"❌ User `{user_id}` is already banned.")
            return
        
        # Update user
        from datetime import datetime
        import MUSIC.core.mongo.base_db as db
        
        collection = db.db.get_collection("users")
        await collection.update_one(
            {"user_id": user_id},
            {
                "$set": {
                    "is_banned": True,
                    "banned_by": admin_id,
                    "banned_at": datetime.now(),
                    "updated_at": datetime.now()
                }
            }
        )
        
        await message.reply(f"✅ User `{user_id}` has been banned.")
        
        # Log to channel
        await self.log_action(
            admin_id,
            "user_banned",
            f"User `{user_id}` banned by {message.from_user.mention}"
        )
    
    async def unban_user(self, message: Message, user_id: int):
        """Unban a user"""
        admin_id = message.from_user.id
        
        # Get user info
        user = await UserDB.get_user(user_id)
        if not user:
            await message.reply(f"❌ User `{user_id}` not found.")
            return
        
        if not user.get("is_banned"):
            await message.reply(f"❌ User `{user_id}` is not banned.")
            return
        
        # Update user
        import MUSIC.core.mongo.base_db as db
        from datetime import datetime
        
        collection = db.db.get_collection("users")
        await collection.update_one(
            {"user_id": user_id},
            {
                "$set": {
                    "is_banned": False,
                    "unbanned_by": admin_id,
                    "unbanned_at": datetime.now(),
                    "updated_at": datetime.now()
                },
                "$unset": {
                    "banned_by": "",
                    "banned_at": ""
                }
            }
        )
        
        await message.reply(f"✅ User `{user_id}` has been unbanned.")
        
        # Log to channel
        await self.log_action(
            admin_id,
            "user_unbanned",
            f"User `{user_id}` unbanned by {message.from_user.mention}"
        )
    
    async def add_premium(self, message: Message, user_id: int):
        """Add premium to user"""
        admin_id = message.from_user.id
        
        # Get user info
        user = await UserDB.get_user(user_id)
        if not user:
            await message.reply(f"❌ User `{user_id}` not found.")
            return
        
        if user.get("is_premium"):
            await message.reply(f"❌ User `{user_id}` is already premium.")
            return
        
        # Update user
        import MUSIC.core.mongo.base_db as db
        from datetime import datetime
        
        collection = db.db.get_collection("users")
        await collection.update_one(
            {"user_id": user_id},
            {
                "$set": {
                    "is_premium": True,
                    "premium_by": admin_id,
                    "premium_at": datetime.now(),
                    "updated_at": datetime.now()
                }
            }
        )
        
        await message.reply(f"✅ User `{user_id}` added to premium users.")
        
        # Notify user
        try:
            await self.app.send_message(
                user_id,
                "🎉 **You've been granted Premium Access!**\n\n"
                "You now have access to all premium features.\n"
                "Thank you for using our bot!"
            )
        except:
            pass
        
        # Log to channel
        await self.log_action(
            admin_id,
            "premium_added",
            f"Premium added to user `{user_id}` by {message.from_user.mention}"
        )
    
    async def remove_premium(self, message: Message, user_id: int):
        """Remove premium from user"""
        admin_id = message.from_user.id
        
        # Get user info
        user = await UserDB.get_user(user_id)
        if not user:
            await message.reply(f"❌ User `{user_id}` not found.")
            return
        
        if not user.get("is_premium"):
            await message.reply(f"❌ User `{user_id}` is not premium.")
            return
        
        # Update user
        import MUSIC.core.mongo.base_db as db
        from datetime import datetime
        
        collection = db.db.get_collection("users")
        await collection.update_one(
            {"user_id": user_id},
            {
                "$set": {
                    "is_premium": False,
                    "premium_removed_by": admin_id,
                    "premium_removed_at": datetime.now(),
                    "updated_at": datetime.now()
                },
                "$unset": {
                    "premium_by": "",
                    "premium_at": ""
                }
            }
        )
        
        await message.reply(f"✅ User `{user_id}` removed from premium users.")
        
        # Log to channel
        await self.log_action(
            admin_id,
            "premium_removed",
            f"Premium removed from user `{user_id}` by {message.from_user.mention}"
        )
    
    async def show_premium_users(self, message: Message):
        """Show all premium users"""
        premium_users = await AdminDB.get_premium_users()
        
        if not premium_users:
            await message.reply("📋 **Premium Users**\n\nNo premium users found.")
            return
        
        text = "📋 **Premium Users**\n\n"
        for i, user in enumerate(premium_users[:20], 1):
            user_id = user.get("user_id")
            premium_at = user.get("premium_at", "")
            added_by = user.get("premium_by", "Unknown")
            
            if premium_at:
                from datetime import datetime
                if isinstance(premium_at, datetime):
                    date_str = premium_at.strftime("%Y-%m-%d")
                else:
                    date_str = str(premium_at)
            else:
                date_str = "Unknown"
            
            text += f"{i}. `{user_id}` - Since: {date_str}\n"
        
        if len(premium_users) > 20:
            text += f"\n... and {len(premium_users) - 20} more users"
        
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔙 Back", callback_data="admin_back")]
        ])
        
        await message.edit_text(text, reply_markup=keyboard)
    
    async def broadcast_message(self, message: Message):
        """Send broadcast message to all users"""
        await message.reply(
            "📢 **Broadcast Message**\n\n"
            "Please send the message you want to broadcast:\n\n"
            "**Format:** Text message with markdown\n"
            "**Note:** This will be sent to all users."
        )
        
        # Wait for broadcast message
        try:
            response = await self.app.listen(
                message.chat.id,
                filters.text & filters.user(message.from_user.id),
                timeout=300
            )
            
            broadcast_text = response.text
            
            # Get all user IDs
            # ⚡ Bolt Optimization: Use get_user_ids() which uses native distinct()
            # instead of loading full documents into memory.
            user_ids = await UserDB.get_user_ids()
            total_users = len(user_ids)
            
            # Send to each user
            success = 0
            failed = 0
            
            progress_msg = await message.reply(
                f"📤 Sending broadcast to {total_users} users...\n"
                f"✅ Successful: {success}\n"
                f"❌ Failed: {failed}"
            )
            
            for user_id in user_ids:
                try:
                    await self.app.send_message(user_id, broadcast_text)
                    success += 1
                except:
                    failed += 1
                
                # Update progress every 10 users
                if (success + failed) % 10 == 0:
                    try:
                        await progress_msg.edit_text(
                            f"📤 Sending broadcast to {total_users} users...\n"
                            f"✅ Successful: {success}\n"
                            f"❌ Failed: {failed}"
                        )
                    except:
                        pass
            
            await progress_msg.edit_text(
                f"✅ **Broadcast Completed**\n\n"
                f"📊 **Results:**\n"
                f"• ✅ Successful: {success} users\n"
                f"• ❌ Failed: {failed} users\n"
                f"• 📨 Total: {total_users} users\n\n"
                f"📝 **Message:**\n{broadcast_text[:200]}..."
            )
            
            # Log broadcast
            await self.log_action(
                message.from_user.id,
                "broadcast_sent",
                f"Broadcast sent to {success} users by {message.from_user.mention}"
            )
            
        except asyncio.TimeoutError:
            await message.reply("⏰ Broadcast cancelled - timeout reached.")
    
    async def set_log_channel(self, message: Message, channel_id: int):
        """Set log channel"""
        try:
            # Test if bot is admin in channel
            chat = await self.app.get_chat(channel_id)
            
            await AdminDB.update_admin_setting("log_channel", channel_id)
            
            # Send test message
            test_msg = await self.app.send_message(
                channel_id,
                "📢 **Log Channel Set Successfully!**\n\n"
                f"This channel will now receive bot logs.\n"
                f"Set by: {message.from_user.mention}"
            )
            
            await message.reply(
                f"✅ Log channel set to: `{channel_id}`\n"
                f"Test message sent: {test_msg.link}"
            )
            
        except Exception as e:
            await message.reply(f"❌ Failed to set log channel: {e}")
    
    async def toggle_free_mode(self, message: Message, enable: bool):
        """Toggle free mode"""
        await AdminDB.update_admin_setting("free_mode", enable)
        
        status = "enabled" if enable else "disabled"
        await message.reply(f"✅ Free mode has been {status}.")
        
        # Log action
        await self.log_action(
            message.from_user.id,
            "free_mode_toggled",
            f"Free mode {status} by {message.from_user.mention}"
        )
    
    async def show_detailed_stats(self, message: Message):
        """Show detailed system statistics"""
        stats = await self.get_system_stats()
        
        if not stats:
            await message.reply("❌ Failed to collect statistics.")
            return
        
        stats_text = (
            f"📊 **Detailed Statistics**\n\n"
            f"**🤖 Bot Info:**\n"
            f"• ⏱ Uptime: `{format_uptime(int(stats['uptime']))}`\n"
            f"• 🧠 Process RAM: `{stats['process_memory']:.2f} MB`\n"
            f"• 👥 Active Workers: `{stats['active_workers']}`\n\n"
            
            f"**👥 User Stats:**\n"
            f"• 👤 Total Users: `{stats['total_users']}`\n"
            f"• 📁 Queued Files: `{stats['total_queued']}`\n"
            f"• 👑 Premium Users: `{stats['total_premium']}`\n"
            f"• 🚫 Banned Users: `{stats['total_banned']}`\n"
            f"• 🌐 Free Mode: `{'✅ ON' if stats['free_mode'] else '❌ OFF'}`\n\n"
            
            f"**💻 System:**\n"
            f"• 🖥 CPU Usage: `{stats['cpu']:.1f}%`\n"
            f"• 🧮 Memory: `{stats['memory']:.1f}%` "
            f"(`{stats['memory_used']:.2f}/{stats['memory_total']:.2f} GB`)\n"
            f"• 💾 Disk: `{stats['disk']:.1f}%` "
            f"(`{stats['disk_used']:.2f}/{stats['disk_total']:.2f} GB`)\n"
            f"• 📡 Network: ↑`{human_readable_size(stats['bytes_sent'])}` "
            f"↓`{human_readable_size(stats['bytes_recv'])}`\n\n"
            
            f"**🗄 Database:**\n"
            f"• 📊 MongoDB: {stats['mongo_status']}\n"
            f"• 🐍 Python: `{platform.python_version()}`\n"
            f"• 🕐 Updated: `{format_timestamp()}`"
        )
        
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 Refresh", callback_data="admin_detailed_stats")],
            [InlineKeyboardButton("🔙 Back", callback_data="admin_back")]
        ])
        
        await message.edit_text(stats_text, reply_markup=keyboard)
    
    async def restart_bot(self, message: Message):
        """Restart the bot"""
        confirm_keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("✅ Yes, Restart", callback_data="confirm_restart"),
                InlineKeyboardButton("❌ No, Cancel", callback_data="admin_back")
            ]
        ])
        
        await message.edit_text(
            "🔁 **Restart Bot**\n\n"
            "⚠️ **Warning:** This will restart the bot!\n"
            "All ongoing processes will be interrupted.\n\n"
            "Are you sure you want to restart the bot?",
            reply_markup=confirm_keyboard
        )
    
    async def confirm_restart(self, message: Message):
        """Confirm and execute restart"""
        await message.edit_text("🔄 **Restarting bot...**\n\nPlease wait a few moments.")
        
        # Send restart notification
        try:
            await self.app.send_message(
                config.OWNER_ID,
                f"🔄 **Bot Restart Initiated**\n\n"
                f"👤 By: {message.from_user.mention}\n"
                f"🕐 Time: {format_timestamp()}"
            )
        except:
            pass
        
        # Log restart
        await self.log_action(
            message.from_user.id,
            "bot_restarted",
            f"Bot restarted by {message.from_user.mention}"
        )
        
        # Restart the bot
        os.execv(sys.executable, [sys.executable] + sys.argv)
    
    async def get_system_stats(self) -> Dict:
        """Get comprehensive system statistics"""
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=0.5)
            
            # Memory usage
            memory = psutil.virtual_memory()
            
            # Disk usage
            disk = psutil.disk_usage('/')
            
            # Bot process info
            process = psutil.Process(os.getpid())
            process_memory = process.memory_info().rss / 1024 / 1024  # MB
            
            # Network
            net_io = psutil.net_io_counters()
            
            # Uptime
            import time
            from MUSIC.core.mongo import db
            uptime = time.time() - db.start_time if hasattr(db, 'start_time') else 0
            
            # User stats
            # ⚡ Bolt Optimization: Use native count_users() instead of loading all users into memory
            total_users = await UserDB.count_users()
            total_premium = await UserDB.count_users({"is_premium": True})
            total_banned = await UserDB.count_users({"is_banned": True})
            
            # Queue stats (simplified)
            from MUSIC.core.mongo.queue_db import QueueDB
            total_queued = 0
            # Note: This would need to be implemented
            
            # Active workers (simplified)
            active_workers = 0  # Would need to track in a global variable
            
            # Admin settings
            admin_settings = await AdminDB.get_admin_settings()
            free_mode = admin_settings.get("free_mode", True)
            
            # MongoDB status
            import MUSIC.core.mongo.base_db as db_inst
            mongo_status = "✅ Online" if db_inst.db.connected else "❌ Offline"
            
            return {
                'cpu': cpu_percent,
                'memory': memory.percent,
                'memory_used': memory.used / 1024 / 1024 / 1024,  # GB
                'memory_total': memory.total / 1024 / 1024 / 1024,  # GB
                'disk': disk.percent,
                'disk_used': disk.used / 1024 / 1024 / 1024,  # GB
                'disk_total': disk.total / 1024 / 1024 / 1024,  # GB
                'process_memory': process_memory,
                'bytes_sent': net_io.bytes_sent,
                'bytes_recv': net_io.bytes_recv,
                'uptime': uptime,
                'total_users': total_users,
                'total_queued': total_queued,
                'active_workers': active_workers,
                'total_banned': total_banned,
                'total_premium': total_premium,
                'free_mode': free_mode,
                'mongo_status': mongo_status
            }
        except Exception as e:
            logger.error(f"Error getting system stats: {e}")
            return {}
    
    async def is_admin(self, user_id: int) -> bool:
        """Check if user is admin"""
        if user_id in config.ADMIN_IDS:
            return True
        
        user = await UserDB.get_user(user_id)
        return user.get("is_admin", False) if user else False
    
    async def log_action(self, admin_id: int, action: str, description: str):
        """Log admin action to log channel"""
        try:
            admin_settings = await AdminDB.get_admin_settings()
            log_channel = admin_settings.get("log_channel")
            
            if log_channel:
                await self.app.send_message(
                    log_channel,
                    f"📝 **Admin Action Log**\n\n"
                    f"👤 Admin: <code>{admin_id}</code>\n"
                    f"🔧 Action: `{action}`\n"
                    f"📝 Description: {description}\n"
                    f"🕐 Time: {format_timestamp()}"
                )
        except Exception as e:
            logger.error(f"Failed to log action: {e}")

# Register admin command handler
def setup_admin_handlers(app: Client):
    """Setup admin command handlers"""
    handler = AdminHandler(app)
    
    @app.on_message(filters.command("admin"))
    async def admin_command(client: Client, message: Message):
        await handler.show_admin_panel(message)
    
    return handler
