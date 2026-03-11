## 2025-03-11 - [Native MongoDB Operations vs In-memory processing]
**Learning:** Using native MongoDB operations like `count_documents()` and `distinct()` is approximately 3-4x faster and significantly more memory-efficient than fetching a full collection with `to_list(length=None)` and processing it in Python. For a collection of 1000 documents, `to_list` took ~940ms while `count_documents` took ~237ms.
**Action:** Always prefer native MongoDB aggregation and query methods over Python-side filtering or counting of large datasets.

## 2025-03-11 - [Sensitive Artifacts in Telegram Bots]
**Learning:** Telegram bots using Pyrogram/Pyrofork generate `.session` files which contain sensitive authentication keys. These files, along with `__pycache__`, are frequently generated during development and testing.
**Action:** Explicitly clean up `.session` files and `__pycache__` directories before generating patches or PRs to prevent security leaks and repository bloat.
