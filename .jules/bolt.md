## 2025-03-23 - [Database Connection Pooling and Native Operations]
**Learning:** Swapping collection and database name arguments in `get_collection` causes the application to look in the wrong place, resulting in empty results or potential data corruption. Standardizing on native MongoDB operations (`count_documents`, `distinct`) is significantly faster and more memory-efficient than fetching full collections into Python lists.
**Action:** Always double-check argument order for `get_collection(name, db_name)`. Replace all instances of `len(await ...to_list())` with native counts.
