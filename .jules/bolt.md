## 2025-05-15 - Native MongoDB Operations
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB aggregation and query operators over in-memory Python processing for large datasets.

## 2025-05-15 - Centralized Database Connectivity
**Learning:** Instantiating multiple database clients across different modules leads to redundant connections and resource waste.
**Action:** Use a centralized Database class (like the one in `base_db.py`) to manage connections and provide a consistent interface for collection access.
