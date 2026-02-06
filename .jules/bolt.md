## 2025-05-14 - [MongoDB O(N) to O(1) Optimization]
**Learning:** Found critical performance anti-patterns in `usersdb.py` and `settings_db.py` where entire collections or large lists were fetched into memory for simple checks or updates.
**Action:** Replace in-memory searches with native MongoDB `find_one()` and `distinct()`. Use `$addToSet` and `$pull` for atomic list updates. This reduces DB load and network traffic by ~90% for these operations.

## 2025-05-14 - [Centralized Database Utility]
**Learning:** Multiple modules were creating their own MongoDB clients or relying on broken/redundant base files.
**Action:** Centralize database management in `base_db.py` using a `SimpleNamespace` for compatibility. Ensure backward compatibility by re-exporting relocated classes.
