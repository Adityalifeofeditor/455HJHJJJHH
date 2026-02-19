## 2025-05-14 - Redundant user database existence checks
**Learning:** Found O(N) existence checks in `usersdb.py` where the entire user document list was fetched into memory to check for a single ID. This is a common bottleneck in early-stage Telegram bots.
**Action:** Replaced with native MongoDB `find_one` and `distinct` operations. Unified database client connection in `base_db.py` to reduce connection pool overhead.
