# Bolt's Journal - Performance Learnings

## 2025-01-30 - [MongoDB Anti-pattern: Loading all documents for existence check]
**Learning:** A common performance bottleneck in this codebase is fetching all user documents or IDs into memory via `to_list(length=None)` or iterating a cursor just to perform simple operations (e.g., counting users or checking existence). This leads to O(N) time and memory complexity which is disastrous for large datasets.
**Action:** Always prefer native MongoDB operations like `find_one()` for existence checks, `count_documents()` for counts, and `distinct()` for fetching unique field values. Use `update_one` with `upsert=True` to avoid "check-then-insert" race conditions and extra round trips.
