# EUR/USD · Validation report

2024-01-02 to 2024-12-31 · 256 published quotes · USD · simulated ECB reference fills

**-0.188% cumulative return.** Starting capital 10,000.00, closing cash 9,981.16. Net P&L -18.84 includes 13.08 in costs.

EUR held at 84 of 256 daily marks. 3 winners in 9 trades (33.33%). Average win 11.98, average loss -9.13. Best trade 18.78, worst -21.43.

Maximum drawdown 0.654% from 2024-01-11 to 2024-07-02. First halt none. Budget breaches 0.

![Daily equity and drawdown](equity.png)

## Losses beyond the planned budget

The next published quote can cross the stop. Excess uses unrounded amounts.

No closed trade exceeded its planned budget.

## Comparisons

Stress multiplies the cost per exchange by 2. Passive portfolios convert 25% or 100% on observation two and sell on the last date. They pay both costs and have no active stops. Cash earns no interest. Exposure is the average daily share held in EUR. Click a variant for its trades.

| Variant | Net USD | Return | Max drawdown | Trades | Exposure | Costs USD |
|---|---:|---:|---:|---:|---:|---:|
| [baseline](baseline/trades.csv) | -18.84 | -0.188% | 0.654% | 9 | 7.99% | 13.08 |
| [stress](stress/trades.csv) | -31.02 | -0.310% | 0.692% | 9 | 7.77% | 25.41 |
| [cash](cash/trades.csv) | +0.00 | +0.000% | 0.000% | 0 | 0.00% | 0.00 |
| [passive25](passive25/trades.csv) | -122.77 | -1.228% | 1.843% | 1 | 24.64% | 1.46 |
| [passive100](passive100/trades.csv) | -491.10 | -4.911% | 7.236% | 1 | 99.22% | 5.85 |
| [strict_no_trend](strict_no_trend/trades.csv) | +46.80 | +0.468% | 0.429% | 5 | 6.38% | 7.30 |
| [relaxed_no_trend](relaxed_no_trend/trades.csv) | -62.11 | -0.621% | 0.732% | 27 | 8.53% | 39.21 |
| [strict_no_momentum](strict_no_momentum/trades.csv) | -2.89 | -0.029% | 0.659% | 5 | 5.60% | 7.27 |
| [relaxed_no_momentum](relaxed_no_momentum/trades.csv) | -107.87 | -1.079% | 1.193% | 27 | 8.34% | 39.08 |
| [strict_no_pullback](strict_no_pullback/trades.csv) | -7.18 | -0.072% | 0.470% | 4 | 7.92% | 5.81 |
| [relaxed_no_pullback](relaxed_no_pullback/trades.csv) | -29.68 | -0.297% | 0.918% | 22 | 9.22% | 31.96 |
| [strict_no_volatility](strict_no_volatility/trades.csv) | -50.44 | -0.504% | 0.953% | 4 | 10.12% | 5.80 |
| [relaxed_no_volatility](relaxed_no_volatility/trades.csv) | -74.87 | -0.749% | 0.928% | 21 | 7.77% | 30.44 |
| [strict_no_downside_concentration](strict_no_downside_concentration/trades.csv) | -36.88 | -0.369% | 0.624% | 4 | 2.84% | 5.80 |
| [relaxed_no_downside_concentration](relaxed_no_downside_concentration/trades.csv) | -1.41 | -0.014% | 0.525% | 16 | 6.74% | 23.32 |

## What changed when one vote was removed?

Strict keeps the 80% entry and 40% exit cutoffs. Relaxed buys with 3 of 4 and sells with 2 or fewer. Return effect is full minus reduced return. Drawdown effect is reduced minus full drawdown. Both use percentage points. Positive favors keeping the factor.

| Factor | Strict trades | Return effect | Drawdown effect | Relaxed trades | Return effect | Drawdown effect | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| trend | 5 | -0.656 | -0.225 | 27 | +0.433 | +0.078 | Return flips |
| momentum | 5 | -0.159 | +0.005 | 27 | +0.890 | +0.539 | Return flips |
| pullback | 4 | -0.117 | -0.184 | 22 | +0.108 | +0.264 | Return flips |
| volatility | 4 | +0.316 | +0.298 | 21 | +0.560 | +0.273 | Higher return with factor |
| downside_concentration | 4 | +0.180 | -0.030 | 16 | -0.174 | -0.129 | Return flips |

Removing a vote also changes trade frequency and costs. Small samples and sign reversals limit conclusions. This run cannot establish future profitability.

## Monthly scorecard

Hit the 0.50% target in 0 of 12 months. 4 positive, 4 negative and 4 unchanged. Month-end values include unsold euros. Gap is return minus target in percentage points.

![Monthly returns](monthly.png)

| Month | End USD | Net USD | Return | Gap | Hit |
|---|---:|---:|---:|---:|---|
| 2024-01 | 9988.76 | -11.24 | -0.112% | -0.612 | No |
| 2024-02 | 9988.76 | +0.00 | +0.000% | -0.500 | No |
| 2024-03 | 9967.34 | -21.43 | -0.215% | -0.715 | No |
| 2024-04 | 9967.34 | +0.00 | +0.000% | -0.500 | No |
| 2024-05 | 9981.32 | +13.98 | +0.140% | -0.360 | No |
| 2024-06 | 9953.21 | -28.11 | -0.282% | -0.782 | No |
| 2024-07 | 9971.15 | +17.94 | +0.180% | -0.320 | No |
| 2024-08 | 9977.69 | +6.54 | +0.066% | -0.434 | No |
| 2024-09 | 9983.78 | +6.10 | +0.061% | -0.439 | No |
| 2024-10 | 9983.78 | +0.00 | +0.000% | -0.500 | No |
| 2024-11 | 9983.78 | +0.00 | +0.000% | -0.500 | No |
| 2024-12 | 9981.16 | -2.62 | -0.026% | -0.526 | No |

[Daily balances](baseline/equity.csv) · [Signals](baseline/decisions.csv) · [Monthly data](baseline/monthly.csv) · [Summary](summary.csv) · [Factor effects](effects.csv)
