import asyncio
import traceback
from pyrogram import filters
from pyrogram.errors import FloodWait, InputUserDeactivated, UserIsBlocked, PeerIdInvalid
from config import OWNER_ID
from MUSIC import app
from MUSIC.core.mongo.usersdb import get_users



# ---------------------------------------------------------------- #

async def send_msg(user_id, message):
    try:
        await message.copy(chat_id=user_id)
        return 200, None
    except FloodWait as e:
        # Bolt ⚡: Correctly handle FloodWait recursively for robust performance
        await asyncio.sleep(e.value)
        return await send_msg(user_id, message)
    except InputUserDeactivated:
        return 400, f"{user_id} : deactivated\n"
    except UserIsBlocked:
        return 400, f"{user_id} : blocked the bot\n"
    except PeerIdInvalid:
        return 400, f"{user_id} : user id invalid\n"
    except Exception:
        return 500, f"{user_id} : {traceback.format_exc()}\n"
    
async def send_forward(user_id, from_chat_id, message_id):
    try:
        await app.forward_messages(chat_id=user_id, from_chat_id=from_chat_id, message_ids=message_id)
        return 200
    except FloodWait as e:
        # Bolt ⚡: Correctly handle FloodWait recursively for robust performance
        await asyncio.sleep(e.value)
        return await send_forward(user_id, from_chat_id, message_id)
    except Exception:
        return 500

# ----------------------------Broadcast---------------------------- #
    
@app.on_message(filters.command("broadcast") & filters.user(OWNER_ID))
async def broadcast(_, message):
    if not message.reply_to_message:
        await message.reply_text("ʀᴇᴘʟʏ ᴛᴏ ᴀ ᴍᴇssᴀɢᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ ɪᴛ.")
        return    
    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ!")
    all_users = (await get_users()) or []
    done_users = 0
    failed_users = 0
    
    for user in all_users:
        try:
            code, res = await send_msg(user, message.reply_to_message)
            if code == 200:
                done_users += 1
            else:
                failed_users += 1
            await asyncio.sleep(0.1)
        except Exception:
            failed_users += 1

    if failed_users == 0:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**",
        )
    else:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**\n\n**ɴᴏᴛᴇ:-** `ᴅᴜᴇ ᴛᴏ sᴏᴍᴇ ɪssᴜᴇ ᴄᴀɴ'ᴛ ᴀʙʟᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ` `{failed_users}` **ᴜsᴇʀs**",
        )


# ----------------------------Announce---------------------------- #
        
@app.on_message(filters.command("announce") & filters.user(OWNER_ID))
async def announced(_, message):
    if not message.reply_to_message:
      return await message.reply_text("Reply To Some Post To Broadcast")

    to_send = message.reply_to_message.id
    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ᴀɴɴᴏᴜɴᴄɪɴɢ!")
    users = await get_users() or []

    done_users = 0
    failed_users = 0
  
    for user in users:
      try:
        code = await send_forward(int(user), message.chat.id, to_send)
        if code == 200:
            done_users += 1
        else:
            failed_users += 1
        await asyncio.sleep(0.1)
      except Exception:
        failed_users += 1
          
    if failed_users == 0:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ᴀɴɴᴏᴜɴᴄᴇᴅ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**",
        )
    else:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ᴀɴɴᴏᴜɴᴄᴇᴅ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**\n\n**ɴᴏᴛᴇ:-** `ᴅᴜᴇ ᴛᴏ sᴏᴍᴇ ɪssᴜᴇ ᴄᴀɴ'ᴛ ᴀʙʟᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ` `{failed_users}` **ᴜsᴇʀs**",
        )
