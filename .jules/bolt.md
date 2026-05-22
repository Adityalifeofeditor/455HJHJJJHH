## 2025-05-15 - Optimized O(N) In-Memory Database Checks
**Learning:** The codebase previously fetched the entire 'users' collection into memory to check for user existence, add users, or delete users. This is extremely inefficient ((N)$ time/space) and doesn't scale.
**Action:** Use native MongoDB operations: `find_one` for existence, `update_one` with `upsert=True` for additions, and projections in `find` to minimize data transfer.
