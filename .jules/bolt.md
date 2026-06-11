## 2025-05-15 - Optimized User Statistics with Native MongoDB Operators
**Learning:** Fetching all user documents from a collection just to count them or filter them by simple flags is extremely inefficient (O(N) time and memory). This creates a massive bottleneck as the user base grows.
**Action:** Always prefer native MongoDB aggregation operators like `count_documents` over in-memory processing (`len(all_users)`). This offloads the work to the database engine and reduces data transfer by orders of magnitude.

## 2025-05-15 - Database Connectivity Optimization
**Learning:** Pinging the database (`admin.command('ping')`) before every query to check connectivity is a high-latency anti-pattern that doubles the number of network round-trips.
**Action:** Implement connection status caching in the database singleton. Only perform a physical ping if the cached connection state is false or during initial startup.
