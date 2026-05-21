## 2025-05-15 - Optimized MongoDB operations and fixed core corruption

**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude. Also, corrupted core files (like `base_db.py` mirroring `extractor.py`) can block development and must be fixed first.

**Action:** Always prefer server-side aggregation (`count_documents`, `distinct`, projections) over fetching full document lists. Verify core class integrity if imports fail unexpectedly.
