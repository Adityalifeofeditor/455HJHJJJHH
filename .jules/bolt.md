## 2025-05-15 - [O(N) Database Lookups in Bot User Management]
**Learning:** Found an anti-pattern where the entire user list was fetched from MongoDB to perform a single user existence check. This results in O(N) time and memory complexity which degrades significantly as the user base grows.
**Action:** Always use `find_one()` for existence checks and `distinct()` for field-specific collection. Use `update_one(..., upsert=True)` to combine existence checks with insertions in a single atomic operation.

## 2025-05-15 - [Pyrogram FloodWait Attribute]
**Learning:** Verified that Pyrogram's `FloodWait` exception uses the `.value` attribute (and sometimes `.x` in older versions) for the sleep duration.
**Action:** Use `.value` and implement recursive retry logic to handle nested flood waits gracefully during bulk operations like broadcasting.
