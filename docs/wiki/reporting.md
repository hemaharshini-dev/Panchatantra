# Phase 5 · Reading performance and factor comparisons

[Wiki home](README.md) · [Previous phase](testing.md) · [Glossary](glossary.md) · [Reporting code](../../panchatantra/report.py) · [Tests](../../tests/test_report.py)

Run `.\.venv\Scripts\python.exe -m panchatantra --report` from the repository root. Open the printed report.md file. These examples use the original settings and 2021–2023 development data. All accounts start at $10,000. No validation or final results appear here.

## Follow one month

Imagine a bank statement that also values euros you still own. At the end of November 2022 the account was worth $9,849.59. At the end of December it was worth $9,916.48.

1. Subtract the starting value from the ending value. December gained **$66.89**.
2. Divide the gain by the starting value. $66.89 ÷ $9,849.59 gives **0.679%**.
3. Compare with the monthly target. 0.679% − 0.500% = **+0.179 percentage points**. This was the only hit in 36 months.

The other 35 months include 14 gains below target, 12 losses and nine unchanged months. A missed target can still mean a profit. A month without any orders can change in value if we already hold euros. June 2022 was the worst month at −$63.85 (−0.644%).

## Read the charts and trade statistics

The equity line shows cash plus euros valued at the day's reference price. The red area measures how far the account is below its previous peak. A larger dip means a larger drawdown. The monthly chart compares each month's return with the dashed target line.

14 wins divided by 29 trades is 48.28%. A winner earned $22.84 on average and a loser lost $24.36 on average. The best trade earned $69.46 and the worst lost $63.13. The average outcome across all trades was −$45.65 ÷ 29, or about −$1.57. Breakeven trades count in the denominator. A strategy that never traded has no win rate.

## Why compare alternatives?

Keeping dollars at zero interest returned 0%. Buying euros once with a quarter of the account returned −2.501%. Converting everything returned −10.004%. Our strategy returned −0.457%. It lost less than both passive euro strategies and more than cash. Average exposure was only 6.70%, calculated by averaging each day's euro value divided by account value. That difference in exposure makes it hard to attribute the result to timing alone.

We also doubled each exchange cost from 0.03% to 0.06%. Net loss rose from $45.65 to $85.14. Costs changed position sizes too, so doubling the original cost bill by hand would give a different answer.

## How do we test a factor?

Think of five voters. Remove one, leave the other four unchanged and repeat the entire simulation. Each row below shows the return without that vote and the number of trades in parentheses.

- **Strict** keeps the 80% buy and 40% sell cutoffs. With four votes, three passes are only 75%, so all four must pass to buy. Sell with zero or one.
- **Relaxed** buys with at least three and sells with two or fewer. This checks whether changing how we count votes reverses the result.

| Vote removed | Strict | Relaxed |
|---|---:|---:|
| Trend | +0.308% (22) | −2.363% (88) |
| Momentum | +1.531% (15) | −1.586% (86) |
| Pullback | −1.486% (14) | −1.647% (55) |
| Volatility | −0.193% (9) | −1.402% (58) |
| Downside concentration | +0.647% (10) | −1.199% (47) |

For pullback, full return minus strict reduced return is −0.457% − (−1.486%) ≈ **+1.029 percentage points**. Removing it also increased maximum drawdown from 2.188% to 2.401% under strict rules and 3.815% under relaxed rules. In effects.csv the drawdown difference is reduced minus full, so a positive difference also favors keeping the factor.

**Common mistake.** Picking the highest number and declaring momentum harmful. Removing momentum changed the number of trades, costs and time invested. Its result reversed across thresholds. Only pullback showed a consistent benefit across both comparisons in this sample. We keep the five-factor baseline unchanged.

## Trace any number

In the timestamped run folder, summary.csv compares all variants and effects.csv compares removed votes. Each variant has four files. Use baseline for the five-factor strategy.

1. Find December 2022 in monthly.csv. Check the November and December closing balances in equity.csv.
2. In trades.csv find trade 1. Use its buy signal date, January 5, 2021, to find all five pass flags in decisions.csv. On January 6 look for the same filled ID.
3. Add all monthly dollar profits. They match total closed trade profits and final cash minus starting cash to a cent. Never add the two profit totals together. Both describe the same account. CSV rates are fractions except columns labeled pp.

<details><summary>Try it · If three of four votes pass while we hold dollars, will both variants buy?</summary>

Only the relaxed variant buys. This is why we report two comparisons instead of treating the strict result as a verdict on a factor.

</details>
