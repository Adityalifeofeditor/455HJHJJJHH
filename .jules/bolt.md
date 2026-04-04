## 2025-04-04 - Native MongoDB Optimization
**Learning:** Fetching full MongoDB collections into Python lists using `to_list(length=None)` just to count documents or extract single fields is a major performance anti-pattern. Native operations like `count_documents` and `distinct` are ~3-4x faster and significantly reduce memory overhead, especially as the database grows.
**Action:** Use `count_documents({})` for totals, `distinct("field")` for IDs, and `find_one` for membership checks instead of in-memory list operations.
