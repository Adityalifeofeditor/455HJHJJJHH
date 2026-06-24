## 2025-05-15 - Database Performance Optimization

**Learning:** In-memory O(N) membership checks (e.g., `if user in await get_users()`) and counting (e.g., `len(await get_all_users())`) are massive bottlenecks as the user base grows. Centralizing database connections via a singleton class ensures proper connection pooling and reduces overhead.

**Action:** Always prefer native MongoDB operators like `find_one`, `count_documents`, and `update_one` with `upsert` over in-memory processing of entire collections. Ensure a single `Database` instance is shared across modules.
