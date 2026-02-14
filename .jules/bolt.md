
## 2025-05-15 - [Database Wrappers and SimpleNamespace]
**Learning:** Wrapping a Motor Database object in a SimpleNamespace for centralized access breaks Motor's dynamic attribute access (e.g., db.collection_name).
**Action:** Use a functional approach like db.get_collection("name") or ensure the wrapper implements __getattr__ if dynamic access is required. Avoid mixing styles across modules.
