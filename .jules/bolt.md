## 2025-05-15 - [Database O(N) In-Memory operations]
**Learning:** Found that the legacy `usersdb.py` was fetching the entire user collection into application memory for every existence check (`get_user`, `add_user`, `del_user`), resulting in O(N) complexity. This causes significant latency and memory pressure as the user base grows.
**Action:** Replace all in-memory collection scans with native MongoDB operators like `find_one`, `update_one` (upsert=True), and `distinct`. This offloads the work to the database engine (O(1) with indexes) and minimizes data transfer.
