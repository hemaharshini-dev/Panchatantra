# Phase 6 · Did the strategy hold up in 2024?

[Wiki home](README.md) · [Previous phase](reporting.md) · [Glossary](glossary.md) · [Tests](../../tests/test_validation.py)

Think of validation as a mock exam. We checked the [settings](../../config.toml) against the earlier run and recorded the 15 comparisons in the [experiment log](../experiments.md) before opening the results. No rule was changed. We reset the wallet to $10,000, used 65 earlier prices for calculations only and replayed the 256 observations in 2024. Never add this balance to development or treat the two runs as one continuous account.

Run `.\.venv\Scripts\python.exe -m panchatantra --split validation --report`. The printed report path leads to a new local folder. Open report.md, then baseline/trades.csv for the individual results. The 2024 results are now known. Any change based on them would be a new experiment on seen data. Keep 2025 closed until the final evaluation.

## What happened to the money?

- **Return.** Closing cash of $9,981.16 minus $10,000 gives −$18.84. Divide by $10,000 and multiply by 100 for −0.188% over the year. This includes $13.08 in conversion costs. Subtracting the costs again would double count them.
- **Wins.** Three winners earned $11.98 on average. Six losers lost $9.13 on average. Even though an average win was larger, there were twice as many losses. Three divided by nine gives a 33.33% win rate. One trade changing from loss to win would move that rate by 11.11 percentage points.
- **Drawdown.** The January 11 peak was $10,014.39. The July 2 low was $9,948.89. Divide the $65.50 decline by the peak to get 0.654%. This stayed below the 5% halt. All nine exits came from scores. No trade exceeded its planned budget. This small sample cannot guarantee the limits will always hold.
- **Time invested.** We held euros at 84 of 256 daily observations (32.81%). Average exposure was 7.99%. The first measure counts days when any euros were held. The second averages the fraction of money held in euros across all days.
- **Targets.** Four months gained, four lost and four were unchanged. July gained $17.94 on about $9,953.21, or 0.180%. It was the best month and still fell 0.320 percentage points short of the 0.50% target. No month reached it.

## Compare alternatives on identical dates

| Strategy | Net dollars | Return | Maximum drawdown |
|---|---:|---:|---:|
| Cash, no interest | 0.00 | 0.000% | 0.000% |
| Five votes | −18.84 | −0.188% | 0.654% |
| Double cost per exchange | −31.02 | −0.310% | 0.692% |
| Hold 25% in EUR initially | −122.77 | −1.228% | 1.843% |
| Hold 100% in EUR initially | −491.10 | −4.911% | 7.236% |

Cash beat the strategy. Both passive euro benchmarks lost more, but held much more of the account in euros. Lower exposure can explain some of the difference. Doubling costs reduced the ending balance by another $12.18.

## Which factors helped?

Remove one vote at a time. Strict needs all four votes to buy and at most one to sell. Relaxed needs at least three to buy and at most two to sell. Compare each return with −0.188% for nine trades. Numbers in parentheses are completed trades.

| Vote removed | Strict | Relaxed | What the 2024 comparison suggests |
|---|---:|---:|---|
| Trend | +0.468% (5) | −0.621% (27) | Removal helped only under strict voting |
| Momentum | −0.029% (5) | −1.079% (27) | Removal helped only under strict voting |
| Pullback | −0.072% (4) | −0.297% (22) | Its consistent development benefit did not repeat |
| Volatility | −0.504% (4) | −0.749% (21) | Removal hurt return and increased drawdown in both |
| Downside concentration | −0.369% (4) | −0.014% (16) | Removal helped return only under relaxed voting and reduced drawdown in both |

Keeping volatility improved return by 0.316 percentage points under strict voting and 0.560 under relaxed voting, calculated before rounding. Its development evidence was mixed. Trend and momentum stayed sensitive to the cutoff. Downside concentration switched which cutoff favored it. No factor showed a consistent return benefit across both cutoffs in both periods.

## Decision for rehearsal

Keep the five original rules and disclose the losses. The software passed its accounting checks. The strategy has not demonstrated profitability. The three-year development result of −0.457% and the one-year validation result of −0.188% cover different lengths. Comparing the totals alone cannot establish an improving trend. Selecting the best four-vote run after seeing only five trades would risk choosing a lucky result.

<details><summary>Try it · An invented example has $10,000 throughout and holds $2,500 in euros on two of ten days. What are time invested and average exposure?</summary>

Time invested is 2 ÷ 10 = 20%. Average exposure is (25% + 25% + eight zeros) ÷ 10 = 5%.

</details>
