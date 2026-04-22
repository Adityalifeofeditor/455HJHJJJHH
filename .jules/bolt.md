## 2026-04-18 - Database Query Optimization
**Learning:** Native MongoDB operations like `count_documents`, `distinct`, and `find_one` are significantly faster and more memory-efficient than fetching full collections into Python lists for processing.
**Action:** Always prefer server-side aggregation and targeted queries over in-memory list manipulations when dealing with database records.
