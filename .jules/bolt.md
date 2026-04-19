## 2026-04-18 - Native MongoDB Optimization
**Learning:** Native MongoDB operations like `count_documents`, `distinct`, and `find_one` are significantly faster and more memory-efficient than fetching full collections into Python and performing operations in-memory. In this codebase, common patterns like `len(await get_users())` or `if user in await get_users()` were bottlenecks.
**Action:** Always prefer native MongoDB aggregation and filtering over O(N) Python-side processing.

## 2026-04-18 - Patch Hygiene
**Learning:** Python binary artifacts (`__pycache__`, `.pyc`) can easily slip into patches if not explicitly cleaned. Malformed diffs can occur when trying to use newly introduced variables as context lines.
**Action:** Always run `find . -name "__pycache__" -type d -exec rm -rf {} +` before final verification and ensure diff context is accurate.
