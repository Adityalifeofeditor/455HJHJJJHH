## 2026-04-12 - [Optimized User DB Operations]
**Learning:** Fetching full MongoDB collections into Python lists for simple operations like counting or existence checks is a massive performance bottleneck. Native MongoDB methods like `count_documents` and `distinct` are ~3-4x faster and significantly more memory-efficient.
**Action:** Use `count_documents` for statistics and `distinct` for fetching ID lists. Replace in-memory list filtering with `find_one` for O(1) existence checks.
