import asyncio
import traceback
import logging
from pyrogram import filters
from pyrogram.errors import FloodWait, InputUserDeactivated, UserIsBlocked, PeerIdInvalid
from config import OWNER_ID
from MUSIC import app
from MUSIC.core.mongo import UserDB

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------- #

async def send_msg(user_id, message):
    try:
        await message.copy(chat_id=user_id)
        return 200, None
    except FloodWait as e:
        await asyncio.sleep(e.x)
        return await send_msg(user_id, message)
    except InputUserDeactivated:
        return 400, f"{user_id} : deactivated\n"
    except UserIsBlocked:
        return 400, f"{user_id} : blocked the bot\n"
    except PeerIdInvalid:
        return 400, f"{user_id} : user id invalid\n"
    except Exception:
        return 500, f"{user_id} : {traceback.format_exc()}\n"
    

# ----------------------------Broadcast---------------------------- #
    
@app.on_message(filters.command("broadcast") & filters.user(OWNER_ID))
async def broadcast(_, message):
    if not message.reply_to_message:
        await message.reply_text("ʀᴇᴘʟʏ ᴛᴏ ᴀ ᴍᴇssᴀɢᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ ɪᴛ.")
        return    

    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ!")

    # Optimized: Get only user IDs, not full user documents
    all_users = await UserDB.get_all_user_ids()
    total_users = len(all_users)

    done_users = 0
    failed_users = 0
    
    for user_id in all_users:
        try:
            status, _ = await send_msg(user_id, message.reply_to_message)
            if status == 200:
                done_users += 1
            else:
                failed_users += 1

            # Small sleep to avoid instant flood
            await asyncio.sleep(0.1)
        except Exception:
            failed_users += 1

        # Update progress every 20 users
        if (done_users + failed_users) % 20 == 0:
            try:
                await exmsg.edit_text(
                    f"**ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ ɪɴ ᴘʀᴏɢʀᴇss...**\n\n"
                    f"✅ **sᴜᴄᴄᴇss:** `{done_users}`\n"
                    f"❌ **ғᴀɪʟᴇᴅ:** `{failed_users}`\n"
                    f"📊 **ᴛᴏᴛᴀʟ:** `{total_users}`"
                )
            except:
                pass

    if failed_users == 0:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ʙʀᴏᴀᴅᴄᴀsᴛᴇᴅ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**",
        )
    else:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ʙʀᴏᴀᴅᴄᴀsᴛᴇᴅ ✅**\n\n"
            f"**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ:** `{done_users}` **ᴜsᴇʀs**\n"
            f"**ғᴀɪʟᴇᴅ ᴛᴏ sᴇɴᴅ:** `{failed_users}` **ᴜsᴇʀs**",
        )


# ----------------------------Announce---------------------------- #
        
@app.on_message(filters.command("announce") & filters.user(OWNER_ID))
async def announced(_, message):
    if not message.reply_to_message:
      return await message.reply_text("Reply To Some Post To Broadcast")

    to_send = message.reply_to_message.id
    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ᴀɴɴᴏᴜɴᴄɪɴɢ!")

    # Optimized: Use server-side distinct for user IDs
    users = await UserDB.get_all_user_ids()
    total_users = len(users)

    done_users = 0
    failed_users = 0
  
    for user_id in users:
      try:
        await _.forward_messages(
            chat_id=int(user_id),
            from_chat_id=message.chat.id,
            message_ids=to_send
        )
        done_users += 1
        await asyncio.sleep(0.5) # Announce is usually heavier
      except Exception:
        failed_users += 1
          
    if failed_users == 0:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ᴀɴɴᴏᴜɴᴄᴇᴅ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**",
        )
    else:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ᴀɴɴᴏᴜɴᴄᴇᴅ ✅**\n\n"
            f"**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ:** `{done_users}` **ᴜsᴇʀs**\n"
            f"**ғᴀɪʟᴇᴅ ᴛᴏ sᴇɴᴅ:** `{failed_users}` **ᴜsᴇʀs**",
        )
