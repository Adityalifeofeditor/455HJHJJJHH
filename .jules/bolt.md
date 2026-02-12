## 2025-02-12 - Native MongoDB Counting Optimization
**Learning:** Fetching all documents into memory to perform simple counts (O(N)) is a major bottleneck. MongoDB's native `count_documents` is significantly more efficient.
**Action:** Always prefer `count_documents` for statistics and `distinct` for retrieving unique fields like user IDs.

## 2025-02-12 - Broken base_db.py in Repository
**Learning:** `MUSIC/core/mongo/base_db.py` was found to be a duplicate of `extractor.py` and lacked the `db` object required by all other database modules. This suggests a previous botched refactor.
**Action:** Restored the centralized database connection in `base_db.py` using a functional style (SimpleNamespace) to satisfy dependencies while adhering to project rules.
