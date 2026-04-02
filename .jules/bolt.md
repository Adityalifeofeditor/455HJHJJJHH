## 2025-05-15 - Native MongoDB Operations vs In-Memory Processing

**Learning:** Fetching entire collections into Python lists for simple operations (counting, existence checks, ID extraction) is a major performance bottleneck. Native MongoDB operations like `count_documents`, `distinct`, and `find_one` are ~3-4x faster and significantly more memory-efficient.

**Action:** Always prefer native MongoDB query operators over in-memory list processing. Use `distinct` for ID retrieval and `count_documents` for statistics.
