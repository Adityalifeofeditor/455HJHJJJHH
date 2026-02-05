## 2025-02-05 - [Inefficient User Counting]
**Learning:** Fetching all user documents from MongoDB using `find({}).to_list(length=None)` just to count them or filter by a simple flag is a major performance bottleneck. As the user base grows, this causes O(N) memory and time complexity on the application side.
**Action:** Always use MongoDB's native `count_documents()` for counting and `distinct()` or projection for fetching specific fields to keep operations O(1) or O(log N) and minimize memory usage.
