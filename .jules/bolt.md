## 2025-05-22 - Optimized Database Operations and User Management

**Learning:** Fetching full MongoDB collections into Python lists using `to_list(length=None)` just to count documents or retrieve IDs is a significant performance anti-pattern. Native MongoDB operations like `count_documents`, `distinct`, and `find_one` are ~3-4x faster and much more memory-efficient. Additionally, centralized connection pooling is critical for asynchronous applications to prevent connection overhead.

**Action:** Always prefer native MongoDB aggregation and query methods over in-memory Python processing. Use `count_documents` for counts, `distinct` for unique ID lists, and `find_one` for existence checks. Ensure a centralized database handler with a managed connection pool (`maxPoolSize`) is used across the entire application.
