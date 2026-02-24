## 2025-05-15 - [Database Performance Anti-pattern]
**Learning:** Fetching all documents into memory via `to_list(length=None)` for simple operations like counting or existence checks is a major performance bottleneck ((N)$ time and memory).
**Action:** Always prefer native MongoDB operations like `count_documents`, `distinct`, or `find_one` to offload processing to the database layer ((1)$ or (\log N)$).
