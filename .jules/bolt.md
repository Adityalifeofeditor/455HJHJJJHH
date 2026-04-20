## 2026-04-18 - [Native MongoDB Operations vs In-Memory Processing]
**Learning:** Native MongoDB operations like `count_documents`, `distinct`, and `find_one` significantly outperform O(N) in-memory processing (e.g., fetching all users into a Python list and then checking existence) by offloading data processing to the database engine.
**Action:** Always prefer native database aggregations and existence checks over fetching full collections for metadata or logic checks.
