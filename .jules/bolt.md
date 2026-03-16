## 2025-05-15 - [Database optimization via native MongoDB operations]
**Learning:** Fetching full document collections into application memory for simple counts or ID lists is a major performance bottleneck (O(N) data transfer and memory). Native operations like `count_documents` and `distinct` are ~3-4x faster and significantly more memory-efficient by performing the work on the database server.
**Action:** Always prefer `count_documents` for counts and `distinct` for fetching specific fields across a collection.

## 2025-05-15 - [Security and Build Artifacts]
**Learning:** Pyrogram bots can generate sensitive `.session` files during local testing or import-time initialization. These files contain authentication credentials. Additionally, Python's `__pycache__` and `.pyc` files are build artifacts that clutter PRs and should never be committed.
**Action:** Explicitly delete `.session`, `__pycache__`, and `.pyc` files before generating final patches or submitting PRs. Use `find . -name "__pycache__" -type d -exec rm -rf {} +` to ensure a clean state.
