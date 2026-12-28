# Phase 4 · Risk management and historical replay

[Wiki home](README.md) · [Glossary](glossary.md) · [Evaluation plan](../03-build-and-validation.md)

A **backtest** replays historical observations one by one. Imagine covering all the later rows in a spreadsheet before deciding what to do today. Only then reveal the next row and execute any waiting order.

## Run it yourself

From the repository root, run `.\.venv\Scripts\python.exe -m panchatantra --backtest`. This rebuilds `reports/development/ledger.json` using the local 2021–2023 observations and current settings. No live order is placed. The 65 warm-up prices are used only for calculations.

Follow the [replay loop](../../panchatantra/backtest.py). Each day the [wallet](../../panchatantra/portfolio.py) first fills the previous order. We value euros at today's reference price and add cash. The [risk rules](../../panchatantra/risk.py) check the account peak and trade stop. The five votes then give a suggested action. A halt takes priority over the trade stop, which takes priority over the score. Multiple exit reasons produce just one sale.

In the ledger, **balance.fill** describes what happened today. **signal** is what the votes suggest. **queued** is the order actually sent for the next observation. **reasons** explains overrides. A blank queued order means no exchange is waiting. The **trades** list links the entry and exit with the same ID. These are simulated conversions at ECB reference rates with assumed costs. We cannot see intraday movements.

## How much can we spend?

Imagine a $10,000 account. The 25% allocation cap allows $2,500. The 0.5% risk budget allows a planned loss of $50. These limits answer different questions.

If the rate falls 2%, a dollar invested keeps 98 cents before costs. We pay 0.03% on entry and receive 0.03% less on sale. So each dollar would return 0.98 × 0.9997 ÷ 1.0003 = about $0.979412 at the exact stop. The planned loss per dollar is about $0.020588.

Divide $50 by the full-precision loss per dollar to get **$2,428.62**. Take the smallest of available dollars ($10,000), allocation cap ($2,500) and risk-based size ($2,428.62). The risk constraint wins. Recalculate this amount for each entry using current equity.

## Follow the first development trade

| Date in 2021 | What happened |
|---|---|
| Jan 5 | All five votes passed. We queued a $2,428.62 purchase. |
| Jan 6 | The quote was 1.2338. Paying 1.2338 × 1.0003 bought about €1,967.82. |
| Jan 18 | The price was 1.2064, below the stop of 1.2338 × 0.98 = 1.209124. The score suggested HOLD at 3/5. Risk overrode it and queued SELL. |
| Jan 19 | The quote recovered to 1.2132. After sale costs we received $2,386.64. The trade lost $41.98. |

The wallet records a trade loss when the sale executes. The account value already reflected the price decline while euros were held. Adding those declines to the completed loss would count them twice.

## Why a loss can exceed the budget

Both breaches followed ordinary score exits. The price was above the stop on the decision date and below it at execution.

| Trade | Decision → execution | Quotes | Budget | Loss | Excess |
|---|---|---|---:|---:|---:|
| 10 | Jan 27 → 28, 2022 | 1.1160 → 1.1138 | $49.63 | $49.99 | $0.35 |
| 13 | Jun 10 → 13, 2022 | 1.0578 → 1.0455 | $49.58 | $63.13 | $13.55 |

We compute excess before rounding. For trade 10, $49.98568 − $49.63382 ≈ $0.35. Trade 13 crossed its 1.05154 stop between Friday and Monday. We cannot assume a sale at the stop. A 5% decline from peak equity would block all new purchases for the rest of the run and queue an exit if needed. That halt was tested on invented prices and never triggered in this historical run.

## Read the result

Across 770 dates, 14 of 29 trades made money (48.28%). The other 15 lost money. There were 26 score exits, two stop exits and one scheduled final sale. The engine blocks new purchases that would only fill on the final observation and queues any necessary liquidation one observation earlier.

Starting at $10,000, the account ended at **$9,954.35**, a **$45.65 loss** over the whole development period. Direct costs of $41.90 are already included. The actual euros held lost about $3.75 from rate changes before those costs. A separate zero-cost strategy could make different trades.

The largest peak-to-trough decline was ($10,017.30 − $9,798.10) ÷ $10,017.30 = **2.188%** from May 25, 2021 to November 3, 2022. This measures the worst temporary fall, not the ending return. See the [tests](../../tests/test_backtest.py) for independent cash checks, original quote checks and repeatability.

<details><summary>Try it · The score says BUY after a 5% halt and cash has recovered. Should we buy?</summary>

No. The halt stays active through the end of that run. A single trade stop alone allows a later entry.

</details>

## Which data can we use?

| Period | Role | Analogy |
|---|---|---|
| July–December 2020 | Warm-up for the first calculations | Background reading |
| 2021–2023 | Development of the rules | Practice problems |
| 2024 | Validation of the proposed strategy | Mock exam |
| 2025 | Final unseen evaluation | Sealed exam |

Using tomorrow's price to decide today is **look-ahead bias**. Trying hundreds of rules and choosing a lucky winner can lead to **overfitting**. Looking at final results and changing the rules would turn the final exam into another practice exercise.

## Four questions to ask about any result

1. **What did we earn after costs?** A $100 profit on $10,000 is a 1% account return. Always check the starting amount and period.
2. **How bad was the worst decline?** Falling from a peak of $10,500 to $9,975 is a $525 decline. Divide by $10,500 to get a 5% drawdown. Maximum drawdown is the largest such decline over the run.
3. **How big were wins and losses?** Nine $10 wins and one $150 loss give a 90% win rate but a $60 net loss. With zero closed trades, win rate is undefined.
4. **What are we comparing against?** A benchmark is a reference strategy, such as keeping dollars or buying euros once and holding them. An ablation test removes one factor and repeats the run. Check whether the number of trades changed too.

The planned 0.5% monthly target is a yardstick. A $10,000 starting balance means a $50 goal for that month. Missing it is information to report.

<details><summary>Try it · The account started at $10,000, peaked at $12,000 and fell to $10,800. Are we ahead or behind?</summary>

Both comparisons matter. We are 8% ahead of the start and 10% below the peak. A positive return can coexist with a substantial drawdown.

</details>
