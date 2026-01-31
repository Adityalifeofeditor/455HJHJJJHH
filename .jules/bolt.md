## 2025-01-31 - [MongoDB O(N) Fetch Anti-pattern]
**Learning:** Found several instances where the entire database collection was fetched into a Python list using `to_list(length=None)` or manual iteration just to perform a single existence check (`user in users`) or to get a count. This is a massive performance bottleneck that grows linearly with the dataset.
**Action:** Use `db.collection.find_one({"key": value})` for existence checks, `db.collection.distinct("field")` for retrieving unique IDs, and `db.collection.count_documents({})` for statistics.
