## 2026-04-18 - [Optimizing MongoDB O(N) collection scans]
**Learning:** Legacy modules in this codebase were fetching full MongoDB collections into memory using `to_list(length=None)` and then performing O(N) existence checks or list operations in Python. This is extremely inefficient as the database grows.
**Action:** Use native MongoDB operations: `find_one` for O(1) existence checks, `update_one` with `upsert=True` for atomic additions, and `distinct` to offload unique value retrieval to the database engine.
