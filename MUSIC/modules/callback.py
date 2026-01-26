import logging
from pyrogram import Client
from pyrogram.types import CallbackQuery
from pyrogram.filters import regex

from MUSIC.modules.admin import AdminHandler
from MUSIC.modules.settings import SettingsHandler
from MUSIC.modules.queue import QueueHandler
from MUSIC import app

logger = logging.getLogger(__name__)

class CallbackHandler:
    """Main callback query handler"""
    
    def __init__(self, app: Client, admin_handler: AdminHandler, 
                 settings_handler: SettingsHandler, queue_handler: QueueHandler):
        self.app = app
        self.admin_handler = admin_handler
        self.settings_handler = settings_handler
        self.queue_handler = queue_handler
    
    async def handle_callback(self, query: CallbackQuery):
        """Route callback queries to appropriate handler"""
        try:
            data = query.data
            
            # Admin callbacks
            if data.startswith("admin_"):
                await self._handle_admin_callback(query)
            
            # Settings callbacks
            elif data.startswith("setting_"):
                await self.settings_handler.handle_setting_callback(query)
            
            # Queue callbacks
            elif data.startswith("cancel_") or data in ["refresh_queue", "view_queue", 
                                                       "start_over", "refresh_stats"]:
                await self._handle_queue_callback(query)
            
            # Other callbacks
            else:
                await query.answer("Unknown command")
                
        except Exception as e:
            logger.error(f"Callback handler error: {e}")
            await query.answer("❌ An error occurred", show_alert=True)
    
    async def _handle_admin_callback(self, query: CallbackQuery):
        """Handle admin callbacks"""
        data = query.data
        
        if data == "admin_back":
            # Go back to admin panel
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.admin_handler.show_admin_panel(message)
            await query.answer()
            
        elif data == "admin_close":
            await query.message.delete()
            await query.answer("Admin panel closed")
            
        elif data == "admin_stats":
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.admin_handler.show_detailed_stats(message)
            
        elif data == "admin_view_premium":
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.admin_handler.show_premium_users(message)
            
        elif data == "admin_broadcast":
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.admin_handler.broadcast_message(message)
            
        elif data == "admin_restart":
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.admin_handler.restart_bot(message)
            
        elif data == "confirm_restart":
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.admin_handler.confirm_restart(message)
            
        elif data.startswith("toggle_free_mode_"):
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            enable = data.split("_")[-1] == "true"
            await self.admin_handler.toggle_free_mode(message, enable)
            
        else:
            await query.answer("Admin feature coming soon!")
    
    async def _handle_queue_callback(self, query: CallbackQuery):
        """Handle queue callbacks"""
        data = query.data
        user_id = query.from_user.id
        
        if data.startswith("cancel_current_"):
            target_user = int(data.split("_")[2])
            if target_user != user_id:
                await query.answer("❌ This is not your queue!", show_alert=True)
                return
            
            # Cancel current file
            await query.answer("⏸ Current file cancelled")
            await query.message.edit_text(
                "⏸ **Current file cancelled**\n\n"
                "Moving to next file in queue..."
            )
            
        elif data.startswith("cancel_all_"):
            target_user = int(data.split("_")[2])
            if target_user != user_id:
                await query.answer("❌ This is not your queue!", show_alert=True)
                return
            
            # Cancel all files
            from MUSIC.core.mongo.queue_db import QueueDB
            await QueueDB.clear_queue(user_id)
            
            await query.answer("🗑 All files cancelled")
            await query.message.edit_text(
                "✅ **Queue Cleared**\n\n"
                "All your pending files have been removed.",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🔄 Start Over", callback_data="start_over")]
                ])
            )
            
        elif data == "view_queue":
            from MUSIC.core.mongo.queue_db import QueueDB
            queue_status = await QueueDB.get_queue(user_id)
            
            if queue_status["total"] == 0:
                await query.answer("Your queue is empty!", show_alert=True)
                return
            
            # Format queue list
            from MUSIC.modules.queue import QueueHandler
            queue_list = self.queue_handler._format_queue_list(queue_status["queue"])
            
            await query.message.edit_text(
                f"📋 **Your Queue**\n\n"
                f"📊 **Total:** {queue_status['total']} files\n"
                f"🎯 **Current:** Position 1\n\n"
                f"**Next in line:**\n{queue_list}",
                reply_markup=InlineKeyboardMarkup([
                    [
                        InlineKeyboardButton("❌ Cancel All", callback_data=f"cancel_all_{user_id}"),
                        InlineKeyboardButton("🔄 Refresh", callback_data="refresh_queue")
                    ]
                ])
            )
            await query.answer("✅ Queue updated")
            
        elif data == "refresh_queue":
            await query.answer("🔄 Refreshing...")
            
            from MUSIC.core.mongo.queue_db import QueueDB
            queue_status = await QueueDB.get_queue(user_id)
            
            from MUSIC.modules.queue import QueueHandler
            queue_list = self.queue_handler._format_queue_list(queue_status["queue"])
            
            await query.message.edit_text(
                f"📋 **Your Queue** (Refreshed)\n\n"
                f"📊 **Total:** {queue_status['total']} files\n"
                f"🎯 **Current:** Position 1\n"
                f"🔄 **Status:** {'Processing' if queue_status['active'] else 'Waiting'}\n\n"
                f"**Next in line:**\n{queue_list}",
                reply_markup=InlineKeyboardMarkup([
                    [
                        InlineKeyboardButton("❌ Cancel All", callback_data=f"cancel_all_{user_id}"),
                        InlineKeyboardButton("🔄 Refresh", callback_data="refresh_queue")
                    ]
                ])
            )
            
        elif data == "start_over":
            await query.message.edit_text(
                "🔄 **Ready to Start**\n\n"
                "Send me audio files to begin processing!"
            )
            await query.answer("✅ Ready!")
            
        elif data == "refresh_stats":
            from pyrogram.types import Message
            message = Message(
                id=query.message.id,
                chat=query.message.chat,
                from_user=query.from_user,
                date=query.message.date
            )
            await self.queue_handler.show_stats(message)
            await query.answer("✅ Stats refreshed!")

# Setup callback handlers
def setup_callbacks(app: Client):
    """Setup all callback handlers"""
    # Create handlers
    from MUSIC.modules.admin import setup_admin_handlers
    from MUSIC.modules.settings import setup_settings_handlers
    from MUSIC.modules.queue import setup_queue_handlers
    
    admin_handler = setup_admin_handlers(app)
    settings_handler = setup_settings_handlers(app)
    queue_handler = setup_queue_handlers(app)
    
    # Create callback handler
    callback_handler = CallbackHandler(app, admin_handler, settings_handler, queue_handler)
    
    # Register callback
    @app.on_callback_query()
    async def callback_query_handler(client: Client, query: CallbackQuery):
        await callback_handler.handle_callback(query)
    
    return callback_handler
