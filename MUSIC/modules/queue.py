import logging
import asyncio
import os
import time
from typing import Dict, List
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.errors import FloodWait, MessageNotModified

from MUSIC.core.mongo import QueueDB, UserDB, SettingsDB, AdminDB
from MUSIC.core.processors.audio_processor import AudioProcessor
from MUSIC.core.processors.file_processor import FileProcessor
from MUSIC.core.extractor import AudioFeatureExtractor
from MUSIC.core.utils import human_readable_size, progress_bar, calculate_eta
import config

logger = logging.getLogger(__name__)

@app.on_message(filters.command("queue"))
async def queue_command(client: Client, message: Message):    
    """Show user's queue status"""
    user_id = message.from_user.id
    
    queue_status = await QueueDB.get_queue(user_id)
    
    if queue_status["total"] == 0:
        await message.reply("📭 **Your queue is empty**\n\nSend me files to add them to your queue!")
        return
    
    # Format queue list
    queue_list = app._format_queue_list(queue_status["queue"])
    
    text = (
        f"📋 **Your Queue Status**\n\n"
        f"📊 **Total Files:** {queue_status['total']}\n"
        f"🎯 **Current Position:** 1\n"
        f"🔄 **Status:** {'Processing' if queue_status['active'] else 'Waiting'}\n\n"
        f"**Next files:**\n{queue_list}"
    )
    
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("❌ Cancel All", callback_data=f"cancel_all_{user_id}"),
            InlineKeyboardButton("🔄 Refresh", callback_data="refresh_queue")
        ]
    ])
    
    await message.reply(text, reply_markup=keyboard)
    
@app.on_message(filters.command("cancel"))
async def cancel_command(client: Client, message: Message):
    """Cancel user's queue"""
    user_id = message.from_user.id
    
    success = await QueueDB.clear_queue(user_id)
    
    if success:
        # Cancel worker if running
        if user_id in app.user_workers:
            try:
                app.user_workers[user_id].cancel()
            except:
                pass
            del app.user_workers[user_id]
        
        await message.reply(
            "✅ **Queue Cancelled**\n\n"
            "All your pending files have been removed from the queue.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Start Over", callback_data="start_over")]
            ])
        )
    else:
        await message.reply("❌ Failed to cancel queue. Please try again.")
        
@app.on_message(filters.command("stats"))
async def stats_command(client: Client, message: Message):    
    """Show bot statistics"""
    try:
        # Get system stats
        import psutil
        import platform
        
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
        
        # User stats
        # BOLT OPTIMIZATION: Use native MongoDB count_documents instead of fetching all users into memory
        total_users = await UserDB.count_users()
        
        # Get queue stats
        total_queued = 0  # This would need to be implemented
        
        # Format stats
        from MUSIC.core.utils import format_uptime
        import time
        
        uptime = time.time() - getattr(app.app, 'start_time', time.time())
        
        stats_text = (
            f"📊 **System Statistics**\n\n"
            f"**🤖 Bot Info:**\n"
            f"• ⏱ Uptime: `{format_uptime(int(uptime))}`\n"
            f"• 🧠 Process RAM: `{process_memory:.2f} MB`\n"
            f"• 👥 Active Workers: `{len(app.user_workers)}`\n"
            f"• 👤 Total Users: `{total_users}`\n"
            f"• 📁 Queued Files: `{total_queued}`\n\n"
            
            f"**💻 System:**\n"
            f"• 🖥 CPU Usage: `{cpu_percent:.1f}%`\n"
            f"• 🧮 Memory: `{memory.percent:.1f}%` "
            f"(`{human_readable_size(memory.used)}/{human_readable_size(memory.total)}`)\n"
            f"• 💾 Disk: `{disk.percent:.1f}%` "
            f"(`{human_readable_size(disk.used)}/{human_readable_size(disk.total)}`)\n"
            f"• 📡 Network: ↑`{human_readable_size(net_io.bytes_sent)}` "
            f"↓`{human_readable_size(net_io.bytes_recv)}`\n\n"
            
            f"**🗄 Database:**\n"
            f"• 📊 MongoDB: `Connected`\n"
            f"• 🐍 Python: `{platform.python_version()}`"
        )
        
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 Refresh", callback_data="refresh_stats")]
        ])
        
        await message.reply(stats_text, reply_markup=keyboard)
        
    except Exception as e:
        logger.error(f"Stats command error: {e}")
        await message.reply("❌ Error collecting statistics")

async def process_audio_file(app, user_id: int, chat_id: int, task: Dict):
    """Process a single audio file"""
    try:
        # Get user settings
        settings = await SettingsDB.get_settings(user_id)
        
        # Get file info
        file_id = task.get("file_id")
        original_filename = task.get("file_name", "Unknown")
        formatted_filename = task.get("formatted_name", original_filename)
        
        # Create status message
        status_msg = await app.app.send_message(
            chat_id,
            app._create_status_message("Starting", formatted_filename, 1, 1, settings),
            reply_markup=app._create_cancel_buttons(user_id)
        )
        
        start_time = time.time()
        
        # Download file
        download_path = os.path.join(
            config.DOWNLOAD_DIR,
            f"{user_id}_{int(start_time)}_{original_filename}"
        )
        
        await app._update_status(
            status_msg, "Downloading", formatted_filename, 0, 100, start_time, settings
        )
        
        # Download with progress
        download_start = time.time()
        current_download = 0
        
        async def download_progress(current, total):
            nonlocal current_download
            current_download = current
            elapsed = time.time() - download_start
            await app._update_status(
                status_msg, "Downloading", formatted_filename,
                current, total, elapsed, settings
            )
        
        input_path = await app.app.download_media(
            file_id,
            file_name=download_path,
            progress=download_progress
        )
        
        if not input_path or not os.path.exists(input_path):
            raise FileNotFoundError("Download failed")
        
        # Extract audio features if enabled
        features = None
        if config.ENABLE_AUDIO_FEATURES:
            features = await AudioFeatureExtractor.extract(input_path)
            if features:
                # Send audio info
                info_text = AudioFeatureExtractor.get_audio_summary(features)
                await app.app.send_message(chat_id, info_text)
        
        # Process based on settings
        if settings.get("compression", True):
            # Compress audio
            await app._update_status(
                status_msg, "Compressing", formatted_filename,
                50, 100, time.time() - start_time, settings
            )
            
            output_path = input_path.rsplit('.', 1)[0] + "_compressed.mp3"
            bitrate = settings.get("bitrate", "128k")
            
            success = await AudioProcessor.compress_audio(input_path, output_path, bitrate)
            if not success:
                raise RuntimeError("Compression failed")
            
            upload_path = output_path
        else:
            upload_path = input_path
        
        # Get audio duration
        duration = await AudioProcessor.get_audio_duration(upload_path)
        file_size = os.path.getsize(upload_path)
        
        # Apply caption formatting
        caption = FileProcessor.apply_caption_format("", settings)
        
        # Add audio track to metadata if set
        audio_track = settings.get("audio_track", "")
        
        # Upload based on settings
        await app._update_status(
            status_msg, "Uploading", formatted_filename,
            75, 100, time.time() - start_time, settings
        )
        
        upload_start = time.time()
        current_upload = 0
        
        async def upload_progress(current, total):
            nonlocal current_upload
            current_upload = current
            elapsed = time.time() - upload_start
            await app._update_status(
                status_msg, "Uploading", formatted_filename,
                current, total, elapsed, settings
            )
        
        # Prepare upload parameters
        upload_params = {
            "chat_id": chat_id,
            "progress": upload_progress
        }
        
        # Add caption if available
        if caption:
            upload_params["caption"] = caption
        
        # Add thumbnail if set
        thumb_url = settings.get("thumb_url", "")
        if thumb_url:
            upload_params["thumb"] = thumb_url
        
        # Add duration
        upload_params["duration"] = int(duration)
        
        # Send based on upload type
        upload_type = settings.get("upload_type", "audio")
        
        if upload_type == "audio":
            upload_params["title"] = os.path.splitext(formatted_filename)[0]
            upload_params["performer"] = "Audio Queue Bot"
            
            if audio_track:
                upload_params["title"] = f"[{audio_track}] {upload_params['title']}"
            
            await app.app.send_audio(
                audio=upload_path,
                **upload_params
            )
        elif upload_type == "voice":
            await app.app.send_voice(
                voice=upload_path,
                **upload_params
            )
        elif upload_type == "document":
            upload_params["file_name"] = formatted_filename
            await app.app.send_document(
                document=upload_path,
                **upload_params
            )
        
        # Cleanup
        try:
            os.remove(input_path)
            if 'output_path' in locals() and upload_path != input_path:
                os.remove(upload_path)
        except:
            pass
        
        # Update status
        elapsed = time.time() - start_time
        await status_msg.edit_text(
            f"✅ **Completed:** `{formatted_filename}`\n"
            f"📊 **Size:** {human_readable_size(file_size)}\n"
            f"⏱ **Time:** {elapsed:.1f}s\n"
            f"✅ **Status:** Successfully processed"
        )
        
        # Update user stats
        await UserDB.update_user_stats(user_id, file_size)
        
        return True
        
    except FloodWait as e:
        await asyncio.sleep(e.value)
        return False
        
    except Exception as e:
        logger.error(f"Error processing file: {e}")
        
        # Cleanup on error
        try:
            if 'input_path' in locals() and os.path.exists(input_path):
                os.remove(input_path)
            if 'output_path' in locals() and 'upload_path' in locals() and upload_path != input_path and os.path.exists(upload_path):
                os.remove(upload_path)
        except:
            pass
        
        return False

async def worker(app, user_id: int, chat_id: int):
    """Worker to process user's queue"""
    worker_task = asyncio.current_task()
    app.user_workers[user_id] = worker_task
    
    try:
        # Check if user is banned
        user = await UserDB.get_user(user_id)
        if user and user.get("is_banned"):
            await app.app.send_message(chat_id, "❌ **You are banned from using this bot!**")
            return
        
        # Check premium status
        admin_settings = await AdminDB.get_admin_settings()
        free_mode = admin_settings.get("free_mode", True)
        
        if not free_mode and not (user and user.get("is_premium")):
            await app.app.send_message(
                chat_id,
                "⚠️ **Premium Required**\n\n"
                "Free mode is currently disabled. You need premium to use this bot.\n"
                "Contact the bot owner for premium access."
            )
            return
        
        # Set queue as active
        await QueueDB.set_queue_active(user_id, True)
        
        while True:
            # Get current queue
            queue_status = await QueueDB.get_queue(user_id)
            
            if not queue_status["queue"]:
                break
            
            if queue_status.get("cancel"):
                await app.app.send_message(chat_id, "❌ Queue processing cancelled")
                break
            
            # Process first task
            task = queue_status["queue"][0]
            success = await app.process_audio_file(user_id, chat_id, task)
            
            # Remove processed task
            if success:
                await QueueDB.remove_from_queue(user_id, 0)
            
            # Small delay before next task
            await asyncio.sleep(1)
    
    except asyncio.CancelledError:
        logger.info(f"Worker cancelled for user {user_id}")
        raise
        
    except Exception as e:
        logger.critical(f"Worker error for user {user_id}: {e}")
        
    finally:
        # Cleanup
        await QueueDB.set_queue_active(user_id, False)
        
        if user_id in app.user_workers:
            del app.user_workers[user_id]

def _format_queue_list(app, queue: List[Dict]) -> str:
    """Format queue list for display"""
    if not queue:
        return "No files in queue"
    
    text = ""
    for i, task in enumerate(queue[:5], 1):
        name = task.get("file_name", "Unknown")
        if len(name) > 30:
            name = name[:27] + "..."
        text += f"{i}. `{name}`\n"
    
    if len(queue) > 5:
        text += f"\n... and {len(queue) - 5} more files"
    
    return text

def _create_status_message(app, stage: str, filename: str, 
                          current: int, total: int, settings: Dict) -> str:
    """Create status message text"""
    return (
        f"📥 **{stage}:** `{filename}`\n"
        f"📊 **Queue:** {current}/{total}\n"
        f"⚙️ **Settings:** {'Compress' if settings['compression'] else 'No Compress'} | {settings['upload_type'].title()}\n"
        f"⏳ **Status:** Starting..."
    )

def _create_cancel_buttons(app, user_id: int) -> InlineKeyboardMarkup:
    """Create cancel buttons"""
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("❌ Cancel Current", callback_data=f"cancel_current_{user_id}"),
            InlineKeyboardButton("🗑 Cancel All", callback_data=f"cancel_all_{user_id}")
        ]
    ])

async def _update_status(app, message: Message, stage: str, filename: str,
                        current: int, total: int, elapsed: float, settings: Dict):
    """Update status message"""
    try:
        speed = current / elapsed if elapsed > 0 else 0
        eta = calculate_eta(current, total, elapsed)
        
        text = (
            f"🎧 **{stage}**\n"
            f"{progress_bar(current, total)}\n"
            f"📊 `{human_readable_size(current)} / {human_readable_size(total)}`\n"
            f"⚡ `{human_readable_size(speed)}/s`\n"
            f"⏳ ETA: `{eta}s`\n"
            f"📄 `{filename}`"
        )
        
        await message.edit_text(text)
    except MessageNotModified:
        pass
    except FloodWait as e:
        await asyncio.sleep(e.value)
    except Exception as e:
        logger.debug(f"Progress update error: {e}")

