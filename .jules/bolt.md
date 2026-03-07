# Bolt's Performance Journal ⚡

## 2025-05-15 - [Database Anti-pattern: Python-side Filtering]
**Learning:** Fetching entire collections into memory for simple existence checks or counting is a major bottleneck in this codebase (O(N) vs O(1)).
**Action:** Always prefer native MongoDB operations like `find_one()`, `count_documents()`, and `distinct()` over Python-side processing.
