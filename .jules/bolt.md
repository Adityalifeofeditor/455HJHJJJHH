## 2024-07-25 - Maintainability Over Micro-Optimization

**Learning:** I attempted a micro-optimization by replacing a dynamic `glob` module loader with a static list. The code review correctly identified this as a major maintainability regression. The risk of future bugs (by developers forgetting to update the static list) far outweighed the negligible performance gain. Additionally, I incorrectly committed a `.pyc` file, highlighting the absence of a `.gitignore` file.

**Action:**
1.  Always prioritize code maintainability and robustness over premature or micro-optimizations.
2.  Before proposing a performance change, ask: "Does this make the code more brittle? Does it create hidden work for future developers?"
3.  Always ensure a proper `.gitignore` file is present before starting work to prevent committing build artifacts. Verify this as part of the initial codebase exploration.
