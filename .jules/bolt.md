## 2025-05-15 - [Database Optimization & Native Queries]
**Learning:** In-memory O(N) processing (e.g., `if user in await get_users()`) is a significant bottleneck as the user base grows. Native MongoDB operations like `count_documents`, `distinct`, and `find_one` reduce data transfer and memory usage by ~95% by offloading aggregation to the database engine. Additionally, connection pooling should be centralized via a singleton to prevent resource exhaustion.

**Action:** Always prefer native MongoDB operators over in-memory list manipulations. Use `update_one` with `upsert=True` to reduce round-trips.

## 2025-05-15 - [Repository Hygiene & Security]
**Learning:** Committing `.session` files (Telegram authentication) or `__pycache__` directories poses security risks and pollutes the repository.
**Action:** Explicitly clean up build artifacts and sensitive session files before submission.
