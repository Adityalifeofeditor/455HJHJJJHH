## 2025-05-22 - [Native MongoDB Operations vs Python-side Filtering]
**Learning:** Found a recurring pattern of fetching all user documents (O(n) memory and network) to perform simple counts or existence checks (O(1) in database). In a bot with thousands of users, this leads to massive performance degradation and potential crashes.
**Action:** Always prefer `count_documents`, `distinct`, and `find_one` over `to_list(length=None)` followed by Python-side processing. Centralizing database connection management also avoids redundant client instantiations.
