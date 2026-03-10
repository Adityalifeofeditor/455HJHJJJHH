## 2025-03-10 - [Database Access Anti-Pattern]
**Learning:** This codebase frequently uses `to_list(length=None)` on full collections to perform simple operations like counting users or checking for existence. This causes (N)$ memory and CPU overhead.
**Action:** Always prefer native MongoDB operations like `count_documents()`, `find_one()` for existence checks, and `distinct()` for fetching unique ID lists. Apply these to both the centralized `UserDB` and legacy `usersdb.py` modules.
