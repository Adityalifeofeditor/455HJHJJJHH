## 2025-04-18 - Native MongoDB Optimization
**Learning:** In-memory processing of MongoDB collections using `to_list(length=None)` is a major performance bottleneck for large datasets. Operations like existence checks and ID retrieval should always use native MongoDB methods (`find_one`, `distinct`, `count_documents`).
**Action:** Always prefer O(1) or indexed database-side operations over O(N) in-memory filtering. Use `upsert=True` with `$setOnInsert` for efficient "add if not exists" logic.

## 2025-04-18 - Hygiene and Security in Telegram Bot Repositories
**Learning:** Pyrogram/Pyrofork generates `.session` files that contain sensitive authentication tokens. These, along with Python build artifacts (`__pycache__`), can easily be accidentally included in PRs if not strictly managed.
**Action:** Always run a cleanup command (`find . -name "*.session" -o -name "__pycache__" -o -name "*.pyc" -delete`) before final verification and submission.
