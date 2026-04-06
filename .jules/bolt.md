## 2025-05-15 - [Database optimization via native MongoDB operations]
**Learning:** Fetching entire collections with `to_list(length=None)` just for counting or membership checks is a common $O(N)$ bottleneck. Using native `count_documents()`, `distinct()`, and `find_one()` provides $O(1)$ or significantly more efficient $O(\log N)$ performance and minimal memory usage.
**Action:** Always prefer native MongoDB aggregation and query methods over Python-side list filtering and counting.

## 2025-05-15 - [Avoid build artifacts in submissions]
**Learning:** Including binary files like `__pycache__` or `.pyc` in a PR is a bad practice that bloats the repository and can cause execution issues.
**Action:** Use a cleanup command like `find . -name "__pycache__" -type d -exec rm -rf {} +` before submitting any changes.
