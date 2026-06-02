import asyncio
import traceback
from pyrogram import filters
from pyrogram.errors import FloodWait, InputUserDeactivated, UserIsBlocked, PeerIdInvalid
from config import OWNER_ID
from MUSIC import app
from MUSIC.core.mongo.user_db import UserDB



# ---------------------------------------------------------------- #

async def send_msg(user_id, message):
    """Utility to send message with flood and error handling"""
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
    except Exception as e:
        return 500, f"{user_id} : {str(e)}\n"
    

# ----------------------------Broadcast---------------------------- #
    
@app.on_message(filters.command("broadcast") & filters.user(OWNER_ID))
async def broadcast(_, message):
    """Broadcast a replied message to all users"""
    if not message.reply_to_message:
        await message.reply_text("ʀᴇᴘʟʏ ᴛᴏ ᴀ ᴍᴇssᴀɢᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ ɪᴛ.")
        return    

    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ!")
    all_users = await UserDB.get_all_user_ids()
    done_users = 0
    failed_users = 0
    
    for user_id in all_users:
        try:
            status, _ = await send_msg(user_id, message.reply_to_message)
            if status == 200:
                done_users += 1
            else:
                failed_users += 1
            await asyncio.sleep(0.1) # Respect Telegram limits
        except Exception:
            failed_users += 1

    await exmsg.edit_text(
        f"**ʙʀᴏᴀᴅᴄᴀsᴛᴇᴅ ✅**\n\n"
        f"**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ:** `{done_users}` **ᴜsᴇʀs**\n"
        f"**ғᴀɪʟᴇᴅ:** `{failed_users}` **ᴜsᴇʀs**"
    )


# ----------------------------Announce---------------------------- #
        
@app.on_message(filters.command("announce") & filters.user(OWNER_ID))
async def announced(_, message):
    """Forward a replied message to all users"""
    if not message.reply_to_message:
      return await message.reply_text("Reply To Some Post To Broadcast")

    to_send = message.reply_to_message.id
    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ᴀɴɴᴏᴜɴᴄɪɴɢ!")
    users = await UserDB.get_all_user_ids()

    done_users = 0
    failed_users = 0
  
    for user_id in users:
      try:
        await _.forward_messages(chat_id=int(user_id), from_chat_id=message.chat.id, message_ids=to_send)
        done_users += 1
        await asyncio.sleep(0.1)
      except FloodWait as e:
        await asyncio.sleep(e.x)
        # Retry once for floodwait in announce
        try:
            await _.forward_messages(chat_id=int(user_id), from_chat_id=message.chat.id, message_ids=to_send)
            done_users += 1
        except:
            failed_users += 1
      except Exception:
        failed_users += 1
          
    await exmsg.edit_text(
        f"**ᴀɴɴᴏᴜɴᴄᴇᴅ ✅**\n\n"
        f"**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ:** `{done_users}` **ᴜsᴇʀs**\n"
        f"**ғᴀɪʟᴇᴅ:** `{failed_users}` **ᴜsᴇʀs**"
    )
