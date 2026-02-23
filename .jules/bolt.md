## 2025-01-31 - [Database Optimization in usersdb.py]
**Learning:** Found a critical performance anti-pattern where a `get_user` function was fetching the ENTIRE user collection into a Python list just to check for a single user's existence. This results in O(N) time and memory complexity on the application side.
**Action:** Replaced full-collection fetches with targeted native MongoDB operations (`find_one`, `distinct`, `upsert`). This reduces Python-side overhead from O(N) to O(1) for existence checks and significantly lowers memory usage during broadcasts.
