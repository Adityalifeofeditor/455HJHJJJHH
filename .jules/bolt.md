# Bolt's Journal - Critical Learnings Only

## 2025-05-15 - [Optimize MongoDB User Operations]
**Learning:** Native MongoDB operations like `find_one`, `distinct`, and `update_one` with `upsert=True` significantly outperform in-memory O(N) processing (e.g., fetching all users to check for existence). This offloads processing to the database engine and drastically reduces data transfer and memory usage.
**Action:** Always prefer native MongoDB operators over in-memory list/dict processing for database collections that can grow large.
