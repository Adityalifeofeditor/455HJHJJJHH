# ⚡ Bolt's Performance Journal

## 2025-06-15 - Optimized User Statistics Retrieval
**Learning:** Fetching all documents from a database just to count them in-memory is an $O(N)$ operation that wastes both network bandwidth and CPU. Native database operators like `count_documents` offload this work to the database engine.
**Learning:** Checking database connectivity via `ping` before every query is a micro-pessimization that doubles latency. Smart caching of connection status is essential for performance.
**Action:** Always prefer native database aggregation/counting over in-memory processing. Use caching for repetitive health checks.

## 2025-06-15 - Repository Hygiene
**Learning:** Binary files and `__pycache__` clutter the repository and can lead to unexpected behavior.
**Action:** Ensure a robust `.gitignore` is present and clean up build artifacts before submission.
