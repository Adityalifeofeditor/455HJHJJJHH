## 2025-03-17 - O(1) User Database Optimizations
**Learning:** In this codebase, user existence checks were performing O(N) full-collection fetches into Python memory. By switching to native MongoDB operations like `find_one` and `distinct`, we can reduce data transfer and memory overhead by orders of magnitude as the user base grows. Also, module-level `asyncio.get_event_loop()` calls can break application startup; `time.time()` is a safer alternative for tracking uptime.

**Action:** Always prefer native MongoDB operations (`count_documents`, `distinct`, `find_one`) over fetching full collections. Centralize database connections to enable connection pooling and reduce handshake overhead.
