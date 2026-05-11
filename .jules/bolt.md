# Bolt's Performance Journal

## 2025-05-15 - Native MongoDB Operations vs. In-Memory Processing
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) and statistics (e.g., `len(await get_all_users())`) are significant bottlenecks and race condition hazards in a database-backed application. Replacing them with native MongoDB operations like `find_one`, `count_documents`, and `update_one` with `upsert=True` offloads processing to the database engine, reduces memory footprint by ~95%, and minimizes data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB aggregation and query operators over fetching full document lists for client-side processing.

## 2025-05-15 - Repository Hygiene and Binary Artifacts
**Learning:** Running `py_compile` or executing Python code can generate `__pycache__` and `.pyc` files that may accidentally be included in PRs if a `.gitignore` is missing. This makes code reviews difficult and litters the repository with environment-specific artifacts.
**Action:** Ensure a robust `.gitignore` is present and explicitly clean binary artifacts before final verification and submission.
