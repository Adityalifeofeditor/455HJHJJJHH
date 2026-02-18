## 2025-02-18 - Optimized User Statistics and Database Access
**Learning:** Fetching all documents into memory using `to_list(length=None)` just to perform counts or filter for IDs is a massive performance bottleneck as the database grows. Native MongoDB operations like `count_documents` and `distinct` are significantly faster and more memory-efficient.
**Action:** Always prefer native MongoDB aggregation or query operators for summary statistics. Avoid O(N) memory patterns for O(1) or summary information.

## 2025-02-18 - Atomic List Operations in MongoDB
**Learning:** The fetch-modify-update pattern for list fields in MongoDB is prone to race conditions and is inefficient. Using atomic operators like `$addToSet` and `$pull` ensures thread-safety and reduces database roundtrips.
**Action:** Use `$addToSet` with `$each` for adding multiple items to a list and `$pull` with `$in` for removing them.
