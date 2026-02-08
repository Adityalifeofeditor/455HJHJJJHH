## 2026-02-08 - [O(N) Database Anti-pattern]
**Learning:** Fetching all user documents into memory with `to_list(length=None)` or manual iteration just to check for existence or count them is a major bottleneck as the user base grows.
**Action:** Always use native MongoDB operations like `find_one()`, `count_documents()`, and `distinct()` with filters to perform these checks on the database side.
