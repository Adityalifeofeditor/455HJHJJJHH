## 2025-05-15 - Optimizing O(N) Database Checks
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard.
**Action:** Replace "fetch all and check" patterns with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and projections `{"field": 1}` to offload processing to the database engine and reduce data transfer by orders of magnitude.

## 2025-05-15 - Broadcast Logic Refinement
**Learning:** Recursive functions handling `FloodWait` must return the awaited result of the recursive call to ensure the status propagates correctly to the caller.
**Action:** Use `return await self_call(...)` in async recursive handlers.
