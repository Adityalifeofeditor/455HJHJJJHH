## 2025-05-15 - [Database Optimizations]
**Learning:** Replaced O(N) operations (fetching all users into memory) with native MongoDB operations (distinct, find_one, atomic updates). This significantly reduces memory usage and improves response times for bot commands like broadcast and settings management.
**Action:** Always prefer native MongoDB operators like `$addToSet`, `$pull`, and `distinct` over fetching full documents for simple collection-wide checks or list modifications.
