# AI assistance log

| Date | Task | AI suggestion or work | Verification | Mistake or limitation | Action |
|---|---|---|---|---|---|
| 2026-12-28 | Plan the system | Proposed optional ML alongside trading rules | Compared scope with the brief and user decision | ML is optional and could reduce time for testing | Initially deferred, then excluded ML to keep the project explainable |
| 2026-12-28 | Phase 0 setup | Created configuration, preview and tests | Ran the CLI and 15 tests | Initial dependency snapshot was taken during installation and omitted matplotlib | Regenerate after installation and verify imports |
| 2026-12-28 | Data pipeline | Wrote ECB normalization, loaders and tests | 26 tests passed including isolated replay of data preparation | Both exports share a publisher | Added calendar and fixed source-row checks |
| 2026-12-28 | Virtual wallet | Implemented delayed orders, cost accounting and demo | 16 wallet cases, 42 total tests passed | Manual orders only | Keep risk enforcement for phase 4 |
| 2026-12-28 | Decisions | Implemented votes and signal explanations | Hand example, future changes, all scores and independent development comparison passed | Signals alone cannot establish profitability | Leave execution to Phase 4 |
| 2026-12-28 | Risk and replay | Added sizing, stops, permanent halt and ledger | 73 tests passed including raw quote and repeatability checks | Two exits exceeded the budget because fills were delayed | Preserve both losses and document the gaps |
| 2026-12-28 | Performance reports | Implemented exports, charts and factor comparisons | 84 tests passed. Baseline matched the saved ledger | Four factor effects reversed across thresholds | Report both conventions and trade counts |
