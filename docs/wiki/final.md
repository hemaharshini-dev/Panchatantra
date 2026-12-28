# Phase 8 · What happened on unseen data?

[Wiki home](README.md) · [One-page design](../../Design.pdf) · [Full report](../../Backtest.pdf) · [Offline demo](../../Demo.html)

Imagine sealing an exam paper while you practice. Before opening 2025 we saved [fingerprints of the inputs and code](../freeze.json) and the exact list of comparisons. The earlier 2025 data checks inspected file structure and integrity. We did not use its returns to choose rules. Once the final evaluation ran, the answers became known. Another run can verify the arithmetic but cannot create a new unseen test.

## Did we make money?

Yes, in the 2025 simulation. Starting with $10,000 we ended with $10,068.11. Subtract the starting money to get $68.11. Divide that by $10,000 to get 0.681% for the year. This already includes $17.59 in simulated exchange costs. The strategy lost $45.65 on the separate three-year development account and $18.84 on the one-year validation account. Do not treat the three wallets as one continuously invested account.

| Question | Answer |
|---|---|
| How often did trades win? | 7 of 12, or 58.33%. Average win $27.49, average loss $24.87. |
| Did we meet the 0.5% monthly goal? | April gained 0.618% and June gained 0.789%. The other ten months missed it. |
| Did we hold euros all year? | 125 of 255 observations, or 49.02% of the time. Average exposure was 11.93% of account value. |
| Worst decline from a peak? | From $10,119.79 on July 1 to $10,022.64 on October 14, down 0.960%. No 5% halt. |
| What if costs doubled? | The same strategy gained $49.11 after higher costs. Position sizing also adjusts for those costs. |

## Follow trade 4 in the saved files

Open [trades.csv](../../evidence/final/baseline/trades.csv) and [decisions.csv](../../evidence/final/baseline/decisions.csv). Find April 24, 2025. Four votes passed. Volatility failed. On April 25 we spent $2,448.11 at a reference rate of 1.1357. The stop price was 1.1357 × 0.98 = 1.112986.

On May 12 the price was 1.1106. Three votes said HOLD, but the stop took priority. The next quote, May 13, was 1.1112. The wallet received $2,393.86 after costs. The loss of $54.25 exceeded the $50.40 budget by $3.85. The price had already crossed the stop before we could act. A planned risk budget cannot guarantee the selling price.

## How good was the result?

Keeping dollars earned $0. Buying euros once with 25% of the account earned $350.51 with a 0.950% drawdown. Investing all of it in euros earned $1,402.03 with a 3.438% drawdown. The original strategy earned less than either euro benchmark. It held fewer euros on average, which limited participation when the euro rose.

## Did every vote help?

In the [final removal tests](../../evidence/final/effects.csv) we kept four votes and used two voting conventions. Strict means four to buy and at most one to sell. Relaxed means three to buy and at most two to sell. Compare each result with the original +0.681%.

| Removed | Strict return | Relaxed return | Reading |
|---|---:|---:|---|
| Trend | +1.441% | +0.368% | Mixed |
| Momentum | +0.938% | +0.728% | Both alternatives earned more |
| Pullback | +1.609% | +0.531% | Mixed |
| Volatility | +2.590% | +0.815% | Both earned more, reversing the 2024 evidence |
| Downside concentration | +2.811% | +0.227% | Mixed |

Some comparisons include as few as three trades. Removing a vote changes trading frequency and costs. The tests describe what happened in this sample. They cannot prove a factor is universally harmful. No rule was changed after seeing these results.

The [14 additional rule experiments](../../experiments/plan.md) stayed on previously examined 2021–2024 data. None earned a profit in both windows. The five-vote rehearsal was also kept separate.

**Common mistake.** A profitable year does not establish consistent profits. Twelve trades and one currency pair give limited evidence, and the simulated daily prices cannot capture intraday moves.

<details><summary>Try it · How much more did passive 25% EUR earn than our system?</summary>

$350.51 − $68.11 = $282.40. Both were profitable. The passive account carried more euro exposure.

</details>
