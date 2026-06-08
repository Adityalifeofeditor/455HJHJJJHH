## 2025-05-15 - Native MongoDB Operations for User Lookups
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck as the user base grows. Replacing these with native MongoDB operations like `find_one` and `update_one` with `upsert=True` offloads processing to the database engine and reduces data transfer.
**Action:** Always prefer server-side MongoDB operators over fetching entire collections for simple existence or update checks. Use `count_documents` for statistics instead of `len(await get_all())`.
