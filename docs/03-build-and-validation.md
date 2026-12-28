# Build and validation plan

Follow the [system specification](02-system-plan.md). Deliver a reproducible report before spending time on presentation. These are planned modules and commands. No backtest has been run.

## Implementation order

Use the [detailed checklist](04-phase-checklist.md) for individual tasks, dependencies and fallback decisions. Stages 1–4 below correspond to phases 1–4. Stage 5 covers phases 5–6 and stage 6 covers phases 7–8. Phase 0 sets up the project.

| Stage | Build | Exit check |
|---|---|---|
| 1. Data | Create virtual environment, pin tested dependencies, add config.toml and data.py. Normalize the ECB snapshot and isolate final rows | Confirm USD per EUR orientation, warm-up coverage, dates, counts and provenance. Development runner cannot load test rows |
| 2. First trade | Build portfolio.py with cash, units, delayed orders, costs and daily equity. Use a hand-written price path first | Opening and closing at an unchanged quote loses exactly the modeled round-trip costs |
| 3. Decisions | Implement factors.py as pure rolling calculations and strategy.py as score plus position rules | Print one trace from raw prices through votes to next observation's fill |
| 4. Limits | Add risk.py, halt state and exit priority. Integrate into backtest.py | Gap losses stay visible, simultaneous exits generate one sell, no entry after halt |
| 5. Evidence | Add report.py, benchmark and factor removal runs on development and validation | Ledger reconciles with monthly totals, plots and metrics. Review weak factors and record choices |
| 6. Release | Freeze configuration, code revision, input hash and experiment log. Run final evaluation once. Package instructions, demo and one-page summary | A second person can reproduce the same trades offline from the same input |

The command-line runner, CSVs, tests and static charts are enough for the baseline. Leave out the dashboard, live feed and extra markets. Consider ML only after the rule-based submission passes rehearsal and before opening the final year.

## Chronological protocol

| Window | Permitted use |
|---|---|
| July–December 2020 | Indicator history only |
| 2021–2023 | Development, trace inspection and accounting checks |
| 2024 | Validation, predeclared comparisons and decision on whether to freeze |
| 2025 | Sealed final evaluation of the frozen strategy and predeclared comparisons |

Start each window with fresh capital and no pending orders. Earlier observations supply indicators only. First eligible signal occurs inside the window. Never concatenate independent runs into a continuous portfolio. Record each experiment's rationale, settings, results and decision. If a bug requires rerunning the final year, retain the original, disclose the fix and label the rerun as exposed.

## Comparisons and results

Run the five-rule strategy, five versions each omitting one vote, a double-cost version, USD cash and passive EUR. For four votes the same percentage thresholds require 4 to enter and at most 1 to exit. This discretization changes trade frequency. As a sensitivity check, repeat all five omissions with 3 of 4 to enter and at most 2 to exit. Show both sets together to reveal threshold effects. Keep risk, dates and costs constant across active variants except for the explicit cost stress.

Passive EUR converts all cash on the first eligible fill date (second observation) and exits on the last, paying both costs. Include a 25% passive allocation for exposure context. Passive portfolios have no active stops. Show average daily EUR value divided by equity for each run.

Report net return, maximum drawdown, closed trades, exposure and total modeled costs for every variant. For each omission show full return minus reduced return and reduced drawdown magnitude minus full drawdown magnitude. Positive values favor the full model. Flag conflicts, low trade counts and reversals between validation and test. Avoid declaring a factor useful solely because one trade changed.

| Output | Definition |
|---|---|
| decisions.csv | Observation date, prices, five values and votes, state, score, reason, intended order and risk flags |
| trades.csv | Signal and fill dates for both legs, units, reference and effective prices, costs, budget, net proceeds less spend, exit reason and breach amount |
| equity.csv | Daily cash, units, marked equity, running peak, drawdown magnitude = 1 − equity / peak and halt flag |
| monthly.csv | Month-end equity less previous month-end equity, divided by prior equity for return. Use starting cash for month one. Include target, gap in percentage points and hit flag |
| report.md | Split labels, net profit, net return, positive net trades / all closed trades, maximum daily drawdown magnitude with peak and trough dates, worst trade, breaches, target hits / months, comparisons and equity and drawdown plots |

## Tests before opening 2025

- Change future prices and assert earlier votes and orders remain identical with a fixed end date. Check a Friday signal fills on the next published observation.
- Verify ties, insufficient history, all gains, one isolated loss and exactly 50% downside concentration. Test 3/5 flat, 4/5 flat, 3/5 invested and 2/5 invested.
- Spend USD 1,000 at a constant quote. Expected loss is 1000 × [1 − 0.9997 / 1.0003], about USD 0.60. Ensure costs are never deducted twice.
- A peak of 10,500 followed by 9,975 triggers the 5% halt. Test gaps, competing sell reasons, end liquidation and no negative balances.
- A flat run has zero drawdown, zero target hits and undefined win rate displayed as N/A. After liquidation, summed monthly dollar profits and closed trade profits must both equal final cash less starting capital within one cent.

## Submission rehearsal

1. Document Python version, environment activation, dependency installation and data acquisition. Proposed commands are `python -m pytest`, `python -m panchatantra --split validation` and `python -m panchatantra --split final`. Verify them in a fresh environment before submission.
2. Demo the market and dates, replay one decision and its eventual exit, then show a loss, monthly misses, benchmark and weakest factor. Use a labeled test case if no stop occurs.
3. Keep one page for design, limits, omissions and AI log. Start the log with AI-assisted brief analysis, research and proposed rules. Record what was checked, actual errors, changes or rejections as they occur. Do not invent mistakes.
4. Rehearse changing the entry threshold on validation only during the 15-minute finalist call. Explain the resulting change in trades while preserving the frozen final report.

