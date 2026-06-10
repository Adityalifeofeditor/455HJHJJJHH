## 2025-05-15 - [Database connection overhead]
**Learning:** Redundant `ping` commands during database connection checks can introduce significant latency in performance-sensitive paths. Native MongoDB operations like `count_documents` are much faster than in-memory O(N) filtering, but their benefits can be negated by excessive connection validation.
**Action:** Use a cached connection status flag in the `Database` singleton and only perform a `ping` if the connection hasn't been established.

## 2025-05-15 - [Repository Cleanliness]
**Learning:** Build artifacts like `__pycache__` and `.pyc` files should never be committed to the repository. They pollute the codebase and can cause unexpected behavior.
**Action:** Always clean up binary artifacts before submission and ensure `.gitignore` properly covers them.
