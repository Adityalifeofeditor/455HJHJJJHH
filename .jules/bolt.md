## 2025-05-15 - Native MongoDB Operations vs In-Memory Processing
**Learning:** Replacing in-memory $O(N)$ checks (e.g., `if user in await get_users()`) with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` significantly reduces CPU, memory, and network overhead. For large user bases, fetching the entire collection just to check existence or count records is a major bottleneck and race condition hazard. Projections like `{"user": 1, "_id": 0}` further optimize the remaining list fetches by reducing payload size.
**Action:** Always prefer server-side MongoDB aggregations and atomic operations over fetching data for client-side processing.

## 2025-05-15 - Corrupted base_db.py and Package Integrity
**Learning:** The `MUSIC/core/mongo/base_db.py` file was found to be corrupted, mirroring `extractor.py` instead of providing the `Database` singleton required by other modules. This blocks development and causes runtime errors. Additionally, erroneous nested import paths (e.g., `MUSIC.MUSIC...`) and binary artifacts (`__pycache__`) in the repository hinder maintainability and security.
**Action:** Prioritize restoring core infrastructure files before applying optimizations. Use `python3 -m compileall` to verify package integrity and ensure `.gitignore` patterns are respected by purging binary artifacts.
