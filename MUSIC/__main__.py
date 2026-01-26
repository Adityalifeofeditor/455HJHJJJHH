import asyncio
import importlib
import logging
import traceback

from pyrogram import idle
from MUSIC.modules import ALL_MODULES
from MUSIC.modules.setup import setup_bot
# ---------------------------- Logging Setup ---------------------------- #
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

log = logging.getLogger(__name__)

# ---------------------------- Event Loop ---------------------------- #
loop = asyncio.get_event_loop()


# ---------------------------- Bot Boot ---------------------------- #
async def sumit_boot():
    try:
        log.info("=" * 50)
        log.info("📦 Attempting to import modules...\n")

        for module in ALL_MODULES:
            try:
                importlib.import_module(f"MUSIC.modules.{module}")
                # log.info(f"✅ {module} imported successfully")
            except Exception as e:
                log.error(
                    f"❌ Error importing {module}: {e}\n"
                    f"{traceback.format_exc()}"
                )

        log.info("✅ All modules imported successfully!")
        log.info("=" * 50)

    except Exception as e:
        log.error(f"❌ Critical error while importing modules: {e}")

    # ---------------------------- boot Owner ---------------------------- #
    try:
        setup_bot(app)
        log.info("📦 Message sent to owner successfully\n")
    except Exception as e:
        log.error(f"❌ Failed to boot: {e}")

    # ---------------------------- ASCII Banner ---------------------------- #
    try:
        log.info(r"""
 ██████╗  ██████╗ ████████╗
 ██╔══██╗██╔═══██╗╚══██╔══╝
 ██████╔╝██║   ██║   ██║   
 ██╔══██╗██║   ██║   ██║   
 ██████╔╝╚██████╔╝   ██║   
 ╚═════╝  ╚═════╝    ╚═╝   
        """)
    except Exception as e:
        log.error(f"❌ Error printing ASCII banner: {e}")

    print("»»»» ʙᴏᴛ ᴅᴇᴘʟᴏʏ sᴜᴄᴄᴇssғᴜʟʟʏ ✨ 🎉")

    await idle()

    print("»» ɢᴏᴏᴅ ʙʏᴇ ! sᴛᴏᴘᴘɪɴɢ ʙᴏᴛ.")


# ---------------------------- Main Entry ---------------------------- #
if __name__ == "__main__":
    try:
        loop.run_until_complete(sumit_boot())
    except KeyboardInterrupt:
        log.warning("🛑 Service stopped by user")
    except Exception as e:
        log.error(f"❌ Fatal error while running bot: {e}")

# ------------------------------------------------------------------ #
