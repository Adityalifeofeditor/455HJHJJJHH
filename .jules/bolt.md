## 2026-04-18 - [Optimized MongoDB User Queries]
**Learning:** Legacy patterns in the codebase often fetched full document collections into Python memory (using `to_list(length=None)`) even for simple operations like counting users or checking existence. This leads to O(N) memory and time complexity in the application layer.
**Action:** Always prefer native MongoDB operations like `count_documents`, `distinct`, and `find_one(projection=...)` to offload work to the database engine and reduce network/memory overhead. Refactored `usersdb.py` and `AdminHandler` to follow this pattern.
