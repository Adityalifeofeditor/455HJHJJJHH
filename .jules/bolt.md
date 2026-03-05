## 2024-05-23 - [Optimization of MongoDB User Operations]
**Learning:** Found a recurring performance bottleneck where the application fetched all user documents into memory (O(N) data transfer) to perform simple operations like counting users or checking existence.
**Action:** Replace Python-side list operations with native MongoDB operators: `count_documents()` for counts, `find_one()` for existence checks, and `distinct()` for fetching ID lists. This reduces memory pressure and network latency by orders of magnitude as the collection grows.
