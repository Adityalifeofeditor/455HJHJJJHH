## 2025-04-30 - Database Optimization using Native MongoDB Operations
**Learning:** Native MongoDB operations like `count_documents`, `distinct`, and `find_one` are significantly faster and more memory-efficient than fetching full collections into Python lists using `to_list(length=None)`. This offloads aggregation and filtering to the database engine.
**Action:** Always prefer `count_documents` for stats and `distinct` for fetching ID lists. Use `find_one` with a projection if only existence is needed.
