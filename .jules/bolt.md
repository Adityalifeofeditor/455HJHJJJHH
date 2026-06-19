## 2025-05-15 - [O(N) Database Anti-pattern]
**Learning:** Fetching full collections into memory for existence checks (`if user in await get_users()`) or counting (`len(await get_users())`) creates a major performance bottleneck as the database grows. It increases data transfer, memory usage, and latency exponentially.
**Action:** Always prefer native MongoDB operators: `find_one` for existence, `count_documents` for statistics, and `update_one` with `upsert=True` for atomic registration.
