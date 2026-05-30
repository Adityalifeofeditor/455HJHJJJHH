## 2025-05-15 - Native MongoDB Operations vs. In-memory O(N) checks
**Learning:** Fetching all user documents just to count them or check for existence is extremely inefficient. Using `count_documents`, `find_one` with projections, and `update_one` with `upsert=True` offloads processing to the database engine and reduces data transfer by orders of magnitude (~95% for large datasets).

**Action:** Always prefer server-side aggregation and filtered queries over `to_list(length=None)` and manual Python loops.

## 2025-05-15 - Redundant Connection Pings
**Learning:** Calling `await db.command('ping')` before every single database operation introduces unnecessary network round-trips, effectively doubling latency for every query. Modern database drivers (like `motor`) handle connection pooling and health checks internally.

**Action:** Remove manual health checks from the critical path of standard queries. Reserve them for diagnostic tools or initialization.
