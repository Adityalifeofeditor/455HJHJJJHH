## 2025-03-30 - [MongoDB Performance Anti-pattern: O(N) in-memory checks]
**Learning:** Fetching full MongoDB collections into Python lists using `to_list(length=None)` just to count documents or check existence is a major performance bottleneck that scales poorly with user growth. Native MongoDB operations like `count_documents`, `distinct`, and `find_one` are significantly faster and more memory-efficient as they perform the logic on the database side and only transfer the necessary result.
**Action:** Always prefer native MongoDB operations over in-memory Python list manipulations for database-related stats or existence checks.

## 2025-03-30 - [Asynchronous Recursion: Missing await in FloodWait handling]
**Learning:** In asynchronous recursive functions (like a broadcast handler retrying on `FloodWait`), failing to `await` the recursive call breaks the asynchronous flow and can lead to unhandled exceptions or incomplete execution.
**Action:** Ensure all recursive calls in `async def` functions are properly awaited.
