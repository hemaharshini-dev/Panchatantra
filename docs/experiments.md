# Experiment log

| Date | Reason | Change | Window | Outcome | Decision |
|---|---|---|---|---|---|
| 2026-12-28 | Verify setup before data work | Add configuration and runner | Preview only, no prices | 15 setup tests passed | Keep planned defaults for development |
| 2026-12-28 | Verify price inputs | Compare ECB ZIP, XML and calendar | July 2020 to December 2025, structural checks only | 1,412 rows matched, offline rebuild identical | Retain separate partitions |
| 2026-12-28 | Verify wallet arithmetic | Replay three exit prices with and without costs | Synthetic only | Zero-cost outcomes +100, 0, -100 USD. With costs +99.28, -0.66, -100.60 USD | Proceed to factor tests |
| 2026-12-28 | Check all five votes | Independent rolling calculations | 2021–2023 | 3,850 of 3,850 votes agreed. Counts for scores 0 through 5 were 6, 101, 259, 282, 101, 21 | Keep defaults. No trades executed |
| 2026-12-28 | Check baseline risk and fills | Replay twice and reconcile original ECB rows | 2021–2023 | Identical ledgers. 29 trades, net −$45.65, costs $41.90, maximum drawdown 2.188%, two budget breaches | Keep defaults for Phase 5 comparisons |
| 2026-12-28 | Evaluate five votes and costs | Compare 15 variants under the planned protocol | 2021–2023 | Only pullback improved return and drawdown under both omission conventions. Baseline met 1/36 monthly targets | Keep all five rules unchanged for validation |

Record changes before running comparisons. Include failed attempts and preserve previous results.
