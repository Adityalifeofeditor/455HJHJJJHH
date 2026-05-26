## 2025-05-15 - Optimized User Existence Checks in MongoDB

**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck as the user base grows. Fetching the entire user list into memory consumes excessive bandwidth and CPU.

**Action:** Replace in-memory membership checks with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `delete_one`. Use field projections in `find` to return only the necessary fields when batch processing is required.
