# Experiment log

| Date | Reason | Change | Window | Outcome | Decision |
|---|---|---|---|---|---|
| 2026-12-28 | Verify setup before data work | Add configuration and runner | Preview only, no prices | 15 setup tests passed | Keep planned defaults for development |
| 2026-12-28 | Verify price inputs | Compare ECB ZIP, XML and calendar | July 2020 to December 2025, structural checks only | 1,412 rows matched, offline rebuild identical | Retain separate partitions |
| 2026-12-28 | Verify wallet arithmetic | Replay three exit prices with and without costs | Synthetic only | Zero-cost outcomes +100, 0, -100 USD. With costs +99.28, -0.66, -100.60 USD | Proceed to factor tests |
| 2026-12-28 | Check all five votes | Independent rolling calculations | 2021–2023 | 3,850 of 3,850 votes agreed. Counts for scores 0 through 5 were 6, 101, 259, 282, 101, 21 | Keep defaults. No trades executed |
| 2026-12-28 | Check baseline risk and fills | Replay twice and reconcile original ECB rows | 2021–2023 | Identical ledgers. 29 trades, net −$45.65, costs $41.90, maximum drawdown 2.188%, two budget breaches | Keep defaults for Phase 5 comparisons |
| 2026-12-28 | Evaluate five votes and costs | Compare 15 variants under the planned protocol | 2021–2023 | Only pullback improved return and drawdown under both omission conventions. Baseline met 1/36 monthly targets | Keep all five rules unchanged for validation |
| 2026-12-28 | Before validation | Matched Phase 5 settings, config.toml SHA-256 7e26ad712b555df7db18085721a82ed5f6d36a3943fae0497132f5412c61ca67 | 2024 only, fresh USD 10,000, 65 prior prices for indicators | Plan unchanged five-vote baseline, double costs, USD, 25% and 100% passive, five omissions at 4/1 and 3/2 | Compare net returns, exposure, holding days, trade counts, drawdown, breaches and target hits. No tuning |
| 2026-12-28 | Validation outcome | No changes to rules. Repeated after empty breach table display fix | 2024 | 9 trades, −$18.84, 0.654% drawdown, 0/12 targets. Only volatility helped both return and drawdown across both conventions. All 62 CSVs identical on repeat | Keep original rules for rehearsal. No demonstrated profitability |
| 2026-12-28 | Rehearse only | Change entry from 80% to 100% in separate TOML | 2024 already seen | Nine trades became four. Loss increased from $18.84 to $32.45. Baseline report reproduced byte for byte | Retain 80% baseline and preserve trial separately |
| 2026-12-28 | Pre-final exploration | Seven rule changes, then seven entry restrictions, each at two cost levels | Known 2021–24 periods in rehearsal copy | None positive in both windows. See [all results](../experiments/plan.md) | Keep original baseline |
| 2026-12-28 | Frozen final evaluation | Original five votes and 14 planned comparison runs, no exploratory changes | 2025 | Net +$68.11, 7/12 wins, 0.960% drawdown, two targets, one risk breach. Passive EUR earned more | Preserve all outputs unchanged. No tuning |

Record changes before running comparisons. Include failed attempts and preserve previous results.
