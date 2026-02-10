# Bolt's Journal - Performance Optimization

## 2025-05-22 - [Codebase Pattern] Centralized Database Utility Anti-pattern
**Learning:** Found that `MUSIC/core/mongo/base_db.py` was a duplicate of `MUSIC/core/extractor.py`, lacking the database connection logic expected by other modules. This forced modules to either fail or implement their own redundant connections. Fetching all documents into memory for simple counts is a major bottleneck in this architecture.
**Action:** Centralize the database connection in `base_db.py` and implement native MongoDB count operations to replace Python-side filtering.
