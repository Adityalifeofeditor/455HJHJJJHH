import asyncio
from pyrogram import filters
from config import OWNER_ID
from MUSIC import app
from MUSIC.core.mongo.user_db import UserDB
from pyrogram.errors import (
    FloodWait,
    InputUserDeactivated,
    UserIsBlocked,
    PeerIdInvalid
)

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
    except Exception as e:
        return 500, f"{user_id} : {str(e)}\n"
    

# ----------------------------Broadcast---------------------------- #
    
@app.on_message(filters.command("broadcast") & filters.user(OWNER_ID))
async def broadcast(_, message):
    if not message.reply_to_message:
        await message.reply_text("ʀᴇᴘʟʏ ᴛᴏ ᴀ ᴍᴇssᴀɢᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ ɪᴛ.")
        return    
    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ!")

    # Efficiently get all user IDs from both schemas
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
            await asyncio.sleep(0.1) # Small delay to avoid flood
        except Exception:
            failed_users += 1

    if failed_users == 0:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ʙʀᴏᴀᴅᴄᴀsᴛᴇᴅ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**",
        )
    else:
        await exmsg.edit_text(
            f"**sᴜᴄᴄᴇssғᴜʟʟʏ ʙʀᴏᴀᴅᴄᴀsᴛᴇᴅ ✅**\n\n**sᴇɴᴛ ᴍᴇssᴀɢᴇ ᴛᴏ** `{done_users}` **ᴜsᴇʀs**\n\n**ɴᴏᴛᴇ:-** `ᴅᴜᴇ ᴛᴏ sᴏᴍᴇ ɪssᴜᴇ ᴄᴀɴ'ᴛ ᴀʙʟᴇ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ` `{failed_users}` **ᴜsᴇʀs**",
        )


# ----------------------------Announce---------------------------- #
# Announce is usually similar to broadcast but often with forwarding
        
@app.on_message(filters.command("announce") & filters.user(OWNER_ID))
async def announced(_, message):
    if not message.reply_to_message:
      return await message.reply_text("Reply To Some Post To Broadcast")

    to_send = message.reply_to_message.id
    from_chat_id = message.chat.id

    exmsg = await message.reply_text("sᴛᴀʀᴛᴇᴅ ᴀɴɴᴏᴜɴᴄɪɴɢ!")

    users = await UserDB.get_all_user_ids()
    done_users = 0
    failed_users = 0
  
    for user_id in users:
      try:
        await app.forward_messages(chat_id=int(user_id), from_chat_id=from_chat_id, message_ids=to_send)
        done_users += 1
        await asyncio.sleep(0.1)
      except FloodWait as e:
        await asyncio.sleep(e.x)
        # Try again once
        try:
            await app.forward_messages(chat_id=int(user_id), from_chat_id=from_chat_id, message_ids=to_send)
            done_users += 1
        except Exception:
            failed_users += 1
      except Exception:
        failed_users += 1
          
    await exmsg.edit_text(
        f"**ᴀɴɴᴏᴜɴᴄᴇᴍᴇɴᴛ ᴄᴏᴍᴘʟᴇᴛᴇᴅ ✅**\n\n**sᴇɴᴛ ᴛᴏ:** `{done_users}`\n**ғᴀɪʟᴇᴅ:** `{failed_users}`"
    )
