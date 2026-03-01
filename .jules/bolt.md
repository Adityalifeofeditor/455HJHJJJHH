## 2025-05-15 - [Optimized MongoDB interactions and fixed import paths]
**Learning:** Fetching entire collections into memory for O(1) existence checks (like user ID lookups) is a major bottleneck. Native MongoDB operations (`find_one`, `distinct`) are significantly faster and more memory-efficient.
**Action:** Always prefer native MongoDB operators like `$addToSet` and `$pull` for list management to avoid race conditions and unnecessary data transfer.
