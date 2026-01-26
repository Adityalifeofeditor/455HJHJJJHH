# 🎧 Audio Queue Bot

> A powerful Telegram bot to manage and play audio files in an organized **queue system** with admin controls, user settings, and smooth callback interactions.

---

## ✨ Features

✅ Smart audio queue management  
✅ Admin-only command controls  
✅ User-specific settings  
✅ Callback-based interactive buttons  
✅ Modular & scalable architecture  
✅ Logging system for debugging  
✅ Clean, maintainable codebase  

---

## 🗂 Project Structure

```text
audio_queue_bot


MUSIC_BOT/
├── config.py
├── __main__.py
├── script.py
├── requirements.txt
├── 📂 core/
│   ├── __init__.py
│   ├── utils.py
│   ├── extractor.py
│   ├── processors/
│   │   ├── __init__.py
│   │   ├── audio_processor.py
│   │   └── file_processor.py
│   └── mongo/
│       ├── __init__.py
│       ├── base_db.py
│       ├── user_db.py
│       ├── admin_db.py
│       ├── queue_db.py
│       └── settings_db.py
├── 📂 modules/
│   ├── __init__.py
│   ├── bot.py
│   ├── admin.py
│   ├── settings.py
│   ├── callback.py
│   ├── queue.py
│   └── start.py
└── 📂 handlers/
    ├── __init__.py
    ├── audio_handler.py
    └── command_handler.py
```
