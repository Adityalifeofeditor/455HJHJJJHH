## 2025-02-16 - Optimization of MongoDB User Retrieval

**Learning:** Using `to_list(length=None)` or iterating over a cursor to count documents or extract a single field (like IDs) is a major performance bottleneck in this codebase. It consumes excessive memory and CPU by fetching full documents into memory.

**Action:** Replace `find({}).to_list(length=None)` with `count_documents()` for counting and `distinct()` for fetching IDs. Use `find_one()` for existence checks instead of linear search in a fetched list.
