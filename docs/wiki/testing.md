# 4 · How to read a backtest

[Wiki home](README.md) · [Glossary](glossary.md) · [Evaluation plan](../03-build-and-validation.md)

A **backtest** replays historical observations one by one. Imagine covering all the later rows in a spreadsheet before deciding what to do today. Only then reveal the next row and execute any waiting order.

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
