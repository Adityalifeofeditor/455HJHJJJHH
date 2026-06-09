## 2025-05-15 - [MongoDB Optimization: Native Ops over In-Memory Processing]
**Learning:** Fetching all documents from a collection to perform counts or filter items in-memory is extremely inefficient and scales poorly (O(N) data transfer and memory usage). MongoDB native operations like `count_documents` and `find_one` offload this work to the database engine (O(1) or O(log N)).
**Action:** Always prefer native MongoDB operators and field projections (`{"field": 1}`) to minimize data transfer and memory pressure.

## 2025-05-15 - [Database Connectivity: Centralized Singleton]
**Learning:** Having multiple `AsyncIOMotorClient` instances across different modules leads to excessive connection pools and inconsistent state.
**Action:** Use a centralized `Database` singleton for connection management and collection access.

## 2025-05-15 - [Repository Hygiene: Binary Artifacts]
**Learning:** Accidentally committing `__pycache__` or `.pyc` files clutters the repo and can cause import issues.
**Action:** Ensure proper `.gitignore` or clean up binary artifacts before submission.
