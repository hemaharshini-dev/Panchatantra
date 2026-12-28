# Panchatantra build checklist

Start at phase 0. Check off an item only when its evidence exists. Phase 0 passed 15 tests and dependency checks. See the [setup instructions and time reserve](../README.md). Rehearsal timing remains part of phase 7. Phase 1 verified 1,412 ECB observations and passed all 26 tests. Phase 2 passed 16 wallet cases and all 42 tests overall. Phase 3 verified 3,850 development votes and passed all 63 tests. Strategy profitability remains untested.

Read [the requirements](01-problem-understanding.md), use [the formulas](02-system-plan.md) as the single source for trading rules and follow [the evaluation protocol](03-build-and-validation.md) for dates and output definitions.

**Main path** — Setup → prices → virtual wallet → five votes → risk and replay → reports → validation → rehearsal → final run.

Build the wallet before the voting logic so that a wrong account balance can be debugged independently of a wrong decision. Phases 2 and 3 can use tiny invented examples while a data problem is being resolved. Historical evaluation requires phase 1 to pass.

## Phase 0 · Make one repeatable starting point

- [x] Update the [phase wiki](wiki/README.md) and glossary for settings and setup tests. Verify the example against the implementation.

- [x] Check the submission deadline against the brief and time remaining. Reserve time for one complete final run, review, demo and packaging. Measure these during rehearsal.
- [x] Create a Python environment, package, tests folder, README and config. Put dates, lookbacks, score thresholds, cash, costs, loss limits and target in one place. Document fractions versus percentages.
- [x] Create an experiment log with date, reason, change, data window, outcome and decision. Start a separate AI log with task, suggestion, verification, mistake if any and action taken.
- [x] Confirm the runner prints the selected window and configuration. Default to development. Reject overlapping evaluation windows, invalid threshold ordering, negative costs or impossible allocations. Require explicit final mode.

**Proceed when** a clean environment runs a smoke test and invalid settings fail with an actionable message. Use a fixed development configuration until a logged change is necessary.

## Phase 1 · Prepare prices and protect the final year

- [x] Update the [phase wiki](wiki/README.md) and glossary for ECB files and split checks. Verify the example against the implementation.

Needs phase 0. Deliver data.py, raw snapshot, cleaned partitions and a source manifest.

- [x] Obtain the ECB file described in the system plan. Check the quote direction against a source row in development. At 1.10 USD per EUR, USD 110 buys EUR 100 before costs.
- [x] Sort dates, reject invalid prices and conflicting duplicates, log exact duplicates removed and review gaps. Confirm each evaluation year has all expected publication dates using the source calendar or a second export. Do not assume 365 rows.
- [x] Partition at ingestion. Keep 2025 prices out of development and validation loaders, charts and exploratory summaries. Record only structural checks and hashes for that partition.
- [x] Verify the first evaluated day has 65 earlier prices. Five returns need six prices, and comparing today's volatility with 60 prior values needs 66 prices including today.

**Proceed when** a second offline load reproduces the cleaned rows and an automated test rejects access beyond the selected window. If the archive fails, try the same series in the ECB portal. If both fail, continue isolated tests on labeled fixtures. Do not claim that fixture results validate EUR/USD.

## Phase 2 · Prove the virtual wallet can count

- [x] Update the [phase wiki](wiki/README.md) and glossary for wallet receipt and costs. Verify the example against the implementation.

Needs phase 0. Deliver portfolio.py and tests using manually scheduled orders.

- [x] Track USD cash, EUR units, entry reference, effective fill, original spend, risk budget and pending order. Give each trade an ID linking signal, fill and exit.
- [x] First set costs to zero in a test. Start at USD 10,000, spend USD 1,100 at 1.10, then sell at 1.20. Expect EUR 1,000 while invested, USD 8,900 remaining cash and USD 10,100 after sale.
- [x] Restore costs. Check the flat-price example in the evaluation protocol. Charge once per side through the effective price. Record cost separately for explanation.
- [x] Reject overspending, negative units, repeated buys while invested and selling without holdings. Check that a pending order changes no cash until its fill.

**Proceed when** the ledger matches hand calculations on rising, falling and unchanged prices. Fix accounting here before interpreting any returns.

## Phase 3 · Explain a decision without moving money

- [x] Update the [phase wiki](wiki/README.md) and glossary for factor calculations and decisions. Verify the example against the implementation.

Needs phase 0. Deliver factors.py and strategy.py.

- [x] Write and test each factor independently. Store the measured value, comparison threshold and pass/fail flag. Use an explicit unavailable state until all five can be evaluated.
- [x] Check equality cases. Equal prices fail the strict trend, momentum and pullback tests. Equal volatility passes. No losses pass. A single nonzero loss fails concentration. An exactly 50% share passes.
- [x] Test every score from 0 through 5 both flat and invested. Flat means holding only USD. Distinguish STAY OUT from HOLD in the explanation. Neither creates an order.
- [x] Produce a readable reason including failed votes. Change later prices and check that earlier values, votes and decisions stay identical.

**Proceed when** a reader can reproduce a complete score by hand. If a factor never changes in development, inspect units, windows and missing values before considering a rule change.

## Phase 4 · Connect rules, risk and execution

- [ ] Update the [phase wiki](wiki/README.md) and glossary for risk limits and replay. Verify the example against the implementation.

Needs phases 1–3 for historical replay. Deliver risk.py and backtest.py.

- [ ] Each day, fill the previously queued order, value the wallet, update peak and drawdown, evaluate risk, then allow a score-based decision. Record actual and intended actions separately. Only the next published observation can fill a new signal.
- [ ] Apply the overall halt before trade stop and ordinary exit. If several trigger, sell once and retain all reasons. A halt blocks further entries for that run. Continue logging cash through the end.
- [ ] Compute buy spend from the smaller permitted amount under the loss budget, allocation cap and available cash. Test which constraint binds. Skip zero spend.
- [ ] Test an overnight gap through the stop, a weekend, simultaneous limits, an early halt, a position spanning months and a signal on the penultimate day. Suppress buys scheduled for the last observation. On that observation execute an existing exit or scheduled liquidation exactly once. Revalue after costs.
- [ ] Replay development twice and compare ledger contents. Inspect one entry and exit against the raw rows. If no trades occur, count eligible days, score frequencies, vetoes and pending orders before changing anything.

**Proceed when** every fill has a prior signal or documented scheduled exit, every loss beyond budget is visible and final holdings are zero.

## Phase 5 · Produce evidence on development data

- [ ] Update the [phase wiki](wiki/README.md) and glossary for performance reports. Verify the example against the implementation.

Needs phase 4. Deliver report.py and separate output directories per run and variant.

- [ ] Generate the four CSVs and report specified in [the evaluation protocol](03-build-and-validation.md). Include the account value and drawdown charts. Use the same daily equity series for charts and calculations.
- [ ] Reconcile final cash minus starting capital with summed monthly dollar profits and closed trade profits to one cent. Include unrealized changes in month-end values. Count a zero-profit trade as closed but not won.
- [ ] Run cash, both passive allocations, doubled costs and each factor removal with both threshold conventions. Check that removing a vote really removes its influence. Include trade counts beside return differences.
- [ ] Test empty trade lists, no losses, a losing month, a month with no orders and a month meeting the target exactly. Report undefined metrics as N/A.

**Proceed when** a reader can trace a monthly figure to daily balances and a trade to its original votes. If reports disagree, return to phase 2 or 4. Never patch the totals manually.

## Phase 6 · Decide whether the baseline works

- [ ] Update the [phase wiki](wiki/README.md) and glossary for validation and comparisons. Verify the example against the implementation.

Needs phase 5. Record proposed settings and comparisons before running validation on 2024.

- [ ] Run with fresh capital and preceding price history for indicators only. Review return after costs, risk breaches, target hits, trade count, time invested and passive comparisons.
- [ ] Document whether removing each factor helped, hurt or was inconclusive. Report changes in trading frequency. If the two threshold conventions disagree, explain the uncertainty.
- [ ] Separate implementation failures from investment outcomes. Correct a bug and log the rerun. If a sound strategy loses money, preserve and explain that result. Record any redesign as another experiment on already seen validation data.

**Proceed when** correctness checks pass and limitations can be explained. Profit is not a release condition. With too few trades to interpret, say so, use a labeled fixture for the mechanics and skip ML. If final prices were already used to guide design, reserve a genuinely untouched period before continuing or disclose that the unseen-test requirement remains unmet.

## Phase 7 · Rehearse before deciding on extras

- [ ] Update the [phase wiki](wiki/README.md) and glossary for rehearsal and reproducibility. Verify the example against the implementation.

Needs phase 6. Keep 2025 closed.

- [ ] Rebuild from README instructions in a fresh environment. Run tests and regenerate validation outputs from the saved input. Record elapsed time and dependency versions.
- [ ] Draft the one-page design, limitations, omissions and AI log. Prepare a short demo using validation data. Practice a configuration change in a separate run directory.
- [ ] Save a restorable baseline with code, configuration, input manifest, reports and instructions. Estimate remaining time from rehearsal, including final review and packaging.

**Default decision** — Go directly to phase 8. Only take the optional branch if all checks pass, validation contains interpretable trades, the team can explain the baseline, and time remains for the entire experiment plus a repeat rehearsal without using the final-run reserve. If unsure, skip ML.

### Optional branch · Test one ML idea

- [ ] If attempted, document the ML experiment and new terms in the [wiki](wiki/README.md).

The proposed small experiment asks whether a learned entry filter improves the existing rules. It is outside the required submission.

1. Keep the same five numeric factors. Use 2021–2023 for training. For a decision at observation t, label whether buying at t+1 and selling at t+6 would earn a positive return after both costs. Discard rows whose exit falls outside training. This fixed horizon is a proxy for the strategy's variable holding period.
2. Fit scaling and one logistic regression on training data alone. If either class is absent, data are too sparse or the pipeline cannot be verified, stop. Keep dependencies separate from the baseline.
3. For a proposed first comparison, allow a rule-approved BUY only when the model score is at least 0.5. Leave exits, sizing, dates, costs and risk unchanged. Compare both on 2024 and count blocked trades. Avoid searching many cutoffs.
4. Log the results even if worse. On unclear benefit, unexplained behavior or deadline pressure, retain the baseline alone. If reporting both, freeze both before phase 8 and repeat rehearsal. The baseline remains the primary submission.

If the final year is already open, defer ML to later research with fresh unseen data.

## Phase 8 · Run once and package

- [ ] Update the [phase wiki](wiki/README.md) and glossary for final evaluation and submission. Verify the example against the implementation.

Needs phase 7. Freeze the exact code revision or source snapshot, configuration, input hashes and list of comparisons.

- [ ] Run the frozen evaluation on 2025. Preserve all variants, including disappointing results. Reconcile totals again. Follow the exposed-rerun policy in the evaluation protocol if a bug is found.
- [ ] Label development, validation and final results separately. Show monthly profit, win rate, largest drawdown, target comparison, costs, loss breaches and factor evidence. Explain simulated reference-price fills.
- [ ] Package working code, setup and data instructions, backtest report, short demo and one-page explanation with AI log. Open each file and check that relative links and chart paths work outside the original machine.
- [ ] Preserve the final output unchanged. Use validation for any live demonstration of code changes.

**Finish when** every submission item in the [brief](../Dumroo-Hackathon-1-Trading-Decision-System.pdf) can be located and reproduced. If time runs short, drop optional experiments and visual polish first. Explicitly disclose any missing requirement.
