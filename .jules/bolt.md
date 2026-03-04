## 2025-03-04 - [Optimize MongoDB User Retrieval]
**Learning:** Fetching all documents into memory for simple existence checks or list building is a common $O(n)$ bottleneck. Using native MongoDB operations like `distinct()`, `find_one()`, and `update_one` with `upsert=True` significantly improves performance and reduces memory pressure.
**Action:** Always check if a database operation can be offloaded to the server before implementing it in Python.

## 2025-03-04 - [Correct Import Paths in Modular Projects]
**Learning:** In modular projects with nested structures, it's easy to encounter redundant package names in imports (e.g., `MUSIC.MUSIC...`). This often indicates a misconfigured environment or a typo in the import statement.
**Action:** Verify the project's root package structure and ensure imports are absolute and concise.
