## 2025-05-15 - [Database Optimization: Native vs In-memory]
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB operators for collection-wide checks and atomic updates.

## 2025-05-15 - [Pyrogram FloodWait Exception]
**Learning:** In the Pyrogram library, the wait time for a `FloodWait` exception is stored in the `.x` attribute, not `.value`.
**Action:** Use `e.x` when handling `FloodWait` in Pyrogram-based bots.
