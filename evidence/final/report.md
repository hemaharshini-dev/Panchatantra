# EUR/USD · Final report

2025-01-02 to 2025-12-31 · 255 published quotes · USD · simulated ECB reference fills

**+0.681% cumulative return.** Starting capital 10,000.00, closing cash 10,068.11. Net P&L +68.11 includes 17.59 in costs.

EUR held at 125 of 255 daily marks. 7 winners in 12 trades (58.33%). Average win 27.49, average loss -24.87. Best trade 54.47, worst -54.25.

Maximum drawdown 0.960% from 2025-07-01 to 2025-10-14. First halt none. Budget breaches 1.

![Daily equity and drawdown](equity.png)

## Losses beyond the planned budget

The next published quote can cross the stop. Excess uses unrounded amounts.

| Trade | Exit fill | Budget | Net P&L | Excess |
|---|---|---:|---:|---:|
| 4 | 2025-05-13 | 50.40 | -54.25 | 3.85 |

## Comparisons

Stress multiplies the cost per exchange by 2. Passive portfolios convert 25% or 100% on observation two and sell on the last date. They pay both costs and have no active stops. Cash earns no interest. Exposure is the average daily share held in EUR. Click a variant for its trades.

| Variant | Net USD | Return | Max drawdown | Trades | Exposure | Costs USD |
|---|---:|---:|---:|---:|---:|---:|
| [baseline](baseline/trades.csv) | +68.11 | +0.681% | 0.960% | 12 | 11.93% | 17.59 |
| [stress](stress/trades.csv) | +49.11 | +0.491% | 1.003% | 12 | 11.60% | 34.16 |
| [cash](cash/trades.csv) | +0.00 | +0.000% | 0.000% | 0 | 0.00% | 0.00 |
| [passive25](passive25/trades.csv) | +350.51 | +3.505% | 0.950% | 1 | 26.56% | 1.61 |
| [passive100](passive100/trades.csv) | +1402.03 | +14.020% | 3.438% | 1 | 99.22% | 6.42 |
| [strict_no_trend](strict_no_trend/trades.csv) | +144.07 | +1.441% | 0.619% | 8 | 9.47% | 11.78 |
| [relaxed_no_trend](relaxed_no_trend/trades.csv) | +36.77 | +0.368% | 0.689% | 28 | 9.23% | 40.91 |
| [strict_no_momentum](strict_no_momentum/trades.csv) | +93.80 | +0.938% | 1.016% | 8 | 13.36% | 11.78 |
| [relaxed_no_momentum](relaxed_no_momentum/trades.csv) | +72.76 | +0.728% | 0.843% | 28 | 9.80% | 40.98 |
| [strict_no_pullback](strict_no_pullback/trades.csv) | +160.90 | +1.609% | 1.082% | 5 | 15.37% | 7.41 |
| [relaxed_no_pullback](relaxed_no_pullback/trades.csv) | +53.12 | +0.531% | 0.825% | 21 | 12.60% | 30.76 |
| [strict_no_volatility](strict_no_volatility/trades.csv) | +259.00 | +2.590% | 0.936% | 3 | 17.39% | 4.52 |
| [relaxed_no_volatility](relaxed_no_volatility/trades.csv) | +81.55 | +0.815% | 0.944% | 24 | 10.39% | 35.18 |
| [strict_no_downside_concentration](strict_no_downside_concentration/trades.csv) | +281.07 | +2.811% | 0.840% | 5 | 12.95% | 7.51 |
| [relaxed_no_downside_concentration](relaxed_no_downside_concentration/trades.csv) | +22.66 | +0.227% | 1.053% | 25 | 9.52% | 36.59 |

## What changed when one vote was removed?

Strict keeps the 80% entry and 40% exit cutoffs. Relaxed buys with 3 of 4 and sells with 2 or fewer. Return effect is full minus reduced return. Drawdown effect is reduced minus full drawdown. Both use percentage points. Positive favors keeping the factor.

| Factor | Strict trades | Return effect | Drawdown effect | Relaxed trades | Return effect | Drawdown effect | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| trend | 8 | -0.760 | -0.341 | 28 | +0.313 | -0.271 | Return flips |
| momentum | 8 | -0.257 | +0.056 | 28 | -0.046 | -0.117 | Lower return with factor |
| pullback | 5 | -0.928 | +0.122 | 21 | +0.150 | -0.135 | Return flips |
| volatility | 3 | -1.909 | -0.024 | 24 | -0.134 | -0.016 | Lower return with factor |
| downside_concentration | 5 | -2.130 | -0.120 | 25 | +0.454 | +0.093 | Return flips |

Removing a vote also changes trade frequency and costs. Small samples and sign reversals limit conclusions. This run cannot establish future profitability.

## Monthly scorecard

Hit the 0.50% target in 2 of 12 months. 5 positive, 5 negative and 2 unchanged. Month-end values include unsold euros. Gap is return minus target in percentage points.

![Monthly returns](monthly.png)

| Month | End USD | Net USD | Return | Gap | Hit |
|---|---:|---:|---:|---:|---|
| 2025-01 | 10000.00 | +0.00 | +0.000% | -0.500 | No |
| 2025-02 | 9990.91 | -9.09 | -0.091% | -0.591 | No |
| 2025-03 | 10020.99 | +30.09 | +0.301% | -0.199 | No |
| 2025-04 | 10082.95 | +61.96 | +0.618% | +0.118 | Yes |
| 2025-05 | 10021.62 | -61.34 | -0.608% | -1.108 | No |
| 2025-06 | 10100.70 | +79.08 | +0.789% | +0.289 | Yes |
| 2025-07 | 10052.00 | -48.70 | -0.482% | -0.982 | No |
| 2025-08 | 10043.24 | -8.76 | -0.087% | -0.587 | No |
| 2025-09 | 10053.76 | +10.52 | +0.105% | -0.395 | No |
| 2025-10 | 10041.97 | -11.79 | -0.117% | -0.617 | No |
| 2025-11 | 10041.97 | +0.00 | +0.000% | -0.500 | No |
| 2025-12 | 10068.11 | +26.14 | +0.260% | -0.240 | No |

[Daily balances](baseline/equity.csv) · [Signals](baseline/decisions.csv) · [Monthly data](baseline/monthly.csv) · [Summary](summary.csv) · [Factor effects](effects.csv)
