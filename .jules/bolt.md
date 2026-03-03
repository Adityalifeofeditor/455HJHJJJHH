# Bolt's Performance Journal

This journal records critical, non-routine performance discoveries and optimizations.

## 2025-05-15 - Optimizing User Database Operations
**Learning:** Fetching all user documents into memory to check for existence or count users is a major bottleneck as the user base grows. Native MongoDB operations like `distinct` and `find_one` are significantly more efficient.
**Action:** Replace `to_list(length=None)` and Python-side filtering with `distinct()`, atomic `update_one` with `upsert=True`, and `find_one()` where possible.
