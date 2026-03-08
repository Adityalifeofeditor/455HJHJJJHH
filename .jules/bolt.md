## 2025-03-08 - [Database] Redundant count queries
**Learning:** Calling a database count query (e.g., `count_documents`) immediately before fetching the entire collection is a performance anti-pattern. The count can be derived locally using `len()` on the fetched list, saving a database round-trip.
**Action:** Only use native count methods when the actual document data is NOT needed for subsequent processing. In broadcast functions where all users are iterated, use `len(users)` instead of a separate count query.
