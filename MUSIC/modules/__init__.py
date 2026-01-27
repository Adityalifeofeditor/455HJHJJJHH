# Statically defined list of modules for faster startup.
# ⚡ When adding a new module, you must add it to this list.
ALL_MODULES = sorted([
    "admin",
    "broadcast",
    "button",
    "callback",
    "command_handler",
    "queue",
    "settings",
    "setup",
    "start",
])
__all__ = ALL_MODULES + ["ALL_MODULES"]
