## 2025-05-15 - [Anti-pattern: O(N) In-memory Processing vs Native DB Ops]
**Learning:** Fetching an entire collection into memory (e.g., `await collection.find({}).to_list(length=None)`) to perform existence checks or counts is a massive performance bottleneck. It consumes excessive memory on the bot and bandwidth between the bot and MongoDB.
**Action:** Always prefer native MongoDB operations like `find_one` for existence checks and `count_documents` for statistics. Use `distinct` when only a specific field (like IDs) is needed.

## 2025-05-15 - [Testing: Bypassing Package __init__.py]
**Learning:** In this codebase, `MUSIC/__init__.py` starts a global event loop and attempts to start a Telegram client. This makes importing submodules for unit testing difficult without a real environment.
**Action:** Use `types.ModuleType` to mock the package hierarchy in sys.modules and `importlib.util` to load specific files without triggering parent package execution.
