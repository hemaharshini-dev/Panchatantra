# AI assistance log

| Date | Task | AI suggestion or work | Verification | Mistake or limitation | Action |
|---|---|---|---|---|---|
| 2026-12-28 | Plan the system | Proposed optional ML alongside trading rules | Compared scope with the brief and user decision | ML is optional and could reduce time for testing | Prioritize rules and defer ML |
| 2026-12-28 | Phase 0 setup | Created configuration, preview and tests | Ran the CLI and 15 tests | Initial dependency snapshot was taken during installation and omitted matplotlib | Regenerate after installation and verify imports |
| 2026-12-28 | Data pipeline | Wrote ECB normalization, loaders and tests | 26 tests passed including isolated replay of data preparation | Both exports share a publisher | Added calendar and fixed source-row checks |
