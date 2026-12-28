# EUR/USD · Development report

2021-01-04 to 2023-12-29 · 770 published quotes · USD · simulated ECB reference fills

**-0.457% cumulative return.** Starting capital 10,000.00, closing cash 9,954.35. Net P&L -45.65 includes 41.90 in costs.

14 winners in 29 trades (48.28%). Average win 22.84, average loss -24.36. Best trade 69.46, worst -63.13.

Maximum drawdown 2.188% from 2021-05-25 to 2022-11-03. First halt none. Budget breaches 2.

![Daily equity and drawdown](equity.png)

## Losses beyond the planned budget

The next published quote can cross the stop. Excess uses unrounded amounts.

| Trade | Exit fill | Budget | Net P&L | Excess |
|---|---|---:|---:|---:|
| 10 | 2022-01-28 | 49.63 | -49.99 | 0.35 |
| 13 | 2022-06-13 | 49.58 | -63.13 | 13.55 |

## Comparisons

Stress multiplies the cost per exchange by 2. Passive portfolios convert 25% or 100% on observation two and sell on the last date. They pay both costs and have no active stops. Cash earns no interest. Exposure is the average daily share held in EUR. Click a variant for its trades.

| Variant | Net USD | Return | Max drawdown | Trades | Exposure | Costs USD |
|---|---:|---:|---:|---:|---:|---:|
| [baseline](baseline/trades.csv) | -45.65 | -0.457% | 2.188% | 29 | 6.70% | 41.90 |
| [stress](stress/trades.csv) | -85.14 | -0.851% | 2.307% | 29 | 6.51% | 81.31 |
| [cash](cash/trades.csv) | +0.00 | +0.000% | 0.000% | 0 | 0.00% | 0.00 |
| [passive25](passive25/trades.csv) | -250.11 | -2.501% | 5.641% | 1 | 23.02% | 1.42 |
| [passive100](passive100/trades.csv) | -1000.43 | -10.004% | 22.475% | 1 | 99.74% | 5.70 |
| [strict_no_trend](strict_no_trend/trades.csv) | +30.81 | +0.308% | 1.487% | 22 | 5.33% | 31.99 |
| [relaxed_no_trend](relaxed_no_trend/trades.csv) | -236.29 | -2.363% | 3.290% | 88 | 8.60% | 125.87 |
| [strict_no_momentum](strict_no_momentum/trades.csv) | +153.14 | +1.531% | 1.544% | 15 | 5.05% | 21.97 |
| [relaxed_no_momentum](relaxed_no_momentum/trades.csv) | -158.63 | -1.586% | 3.127% | 86 | 8.41% | 123.19 |
| [strict_no_pullback](strict_no_pullback/trades.csv) | -148.57 | -1.486% | 2.401% | 14 | 6.56% | 20.15 |
| [relaxed_no_pullback](relaxed_no_pullback/trades.csv) | -164.72 | -1.647% | 3.815% | 55 | 7.58% | 78.80 |
| [strict_no_volatility](strict_no_volatility/trades.csv) | -19.26 | -0.193% | 2.141% | 9 | 7.92% | 13.01 |
| [relaxed_no_volatility](relaxed_no_volatility/trades.csv) | -140.21 | -1.402% | 3.128% | 58 | 6.08% | 83.33 |
| [strict_no_downside_concentration](strict_no_downside_concentration/trades.csv) | +64.67 | +0.647% | 1.241% | 10 | 5.96% | 14.56 |
| [relaxed_no_downside_concentration](relaxed_no_downside_concentration/trades.csv) | -119.89 | -1.199% | 2.586% | 47 | 6.13% | 67.56 |

## What changed when one vote was removed?

Strict keeps the 80% entry and 40% exit cutoffs. Relaxed buys with 3 of 4 and sells with 2 or fewer. Return effect is full minus reduced return. Drawdown effect is reduced minus full drawdown. Both use percentage points. Positive favors keeping the factor.

| Factor | Strict trades | Return effect | Drawdown effect | Relaxed trades | Return effect | Drawdown effect | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| trend | 22 | -0.765 | -0.702 | 88 | +1.906 | +1.101 | Return flips |
| momentum | 15 | -1.988 | -0.644 | 86 | +1.130 | +0.938 | Return flips |
| pullback | 14 | +1.029 | +0.213 | 55 | +1.191 | +1.627 | Higher return with factor |
| volatility | 9 | -0.264 | -0.048 | 58 | +0.946 | +0.940 | Return flips |
| downside_concentration | 10 | -1.103 | -0.947 | 47 | +0.742 | +0.398 | Return flips |

Removing a vote also changes trade frequency and costs. Small samples and sign reversals limit conclusions. This development run cannot establish future profitability.

## Monthly scorecard

Hit the 0.50% target in 1 of 36 months. 15 positive, 12 negative and 9 unchanged. Month-end values include unsold euros. Gap is return minus target in percentage points.

![Monthly returns](monthly.png)

| Month | End USD | Net USD | Return | Gap | Hit |
|---|---:|---:|---:|---:|---|
| 2021-01 | 9958.02 | -41.98 | -0.420% | -0.920 | No |
| 2021-02 | 9960.57 | +2.55 | +0.026% | -0.474 | No |
| 2021-03 | 9960.57 | +0.00 | +0.000% | -0.500 | No |
| 2021-04 | 9979.21 | +18.64 | +0.187% | -0.313 | No |
| 2021-05 | 10004.75 | +25.54 | +0.256% | -0.244 | No |
| 2021-06 | 9958.47 | -46.28 | -0.463% | -0.963 | No |
| 2021-07 | 9958.47 | +0.00 | +0.000% | -0.500 | No |
| 2021-08 | 9949.85 | -8.62 | -0.087% | -0.587 | No |
| 2021-09 | 9947.79 | -2.06 | -0.021% | -0.521 | No |
| 2021-10 | 9952.89 | +5.10 | +0.051% | -0.449 | No |
| 2021-11 | 9938.24 | -14.65 | -0.147% | -0.647 | No |
| 2021-12 | 9926.76 | -11.47 | -0.115% | -0.615 | No |
| 2022-01 | 9876.78 | -49.99 | -0.504% | -1.004 | No |
| 2022-02 | 9883.39 | +6.61 | +0.067% | -0.433 | No |
| 2022-03 | 9916.95 | +33.56 | +0.340% | -0.160 | No |
| 2022-04 | 9916.95 | +0.00 | +0.000% | -0.500 | No |
| 2022-05 | 9916.95 | +0.00 | +0.000% | -0.500 | No |
| 2022-06 | 9853.10 | -63.85 | -0.644% | -1.144 | No |
| 2022-07 | 9861.13 | +8.03 | +0.082% | -0.418 | No |
| 2022-08 | 9838.75 | -22.38 | -0.227% | -0.727 | No |
| 2022-09 | 9838.75 | +0.00 | +0.000% | -0.500 | No |
| 2022-10 | 9845.44 | +6.69 | +0.068% | -0.432 | No |
| 2022-11 | 9849.59 | +4.15 | +0.042% | -0.458 | No |
| 2022-12 | 9916.48 | +66.89 | +0.679% | +0.179 | Yes |
| 2023-01 | 9901.58 | -14.89 | -0.150% | -0.650 | No |
| 2023-02 | 9923.95 | +22.36 | +0.226% | -0.274 | No |
| 2023-03 | 9923.95 | +0.00 | +0.000% | -0.500 | No |
| 2023-04 | 9940.96 | +17.01 | +0.171% | -0.329 | No |
| 2023-05 | 9888.02 | -52.94 | -0.533% | -1.033 | No |
| 2023-06 | 9888.02 | +0.00 | +0.000% | -0.500 | No |
| 2023-07 | 9931.48 | +43.46 | +0.440% | -0.060 | No |
| 2023-08 | 9910.59 | -20.89 | -0.210% | -0.710 | No |
| 2023-09 | 9910.59 | +0.00 | +0.000% | -0.500 | No |
| 2023-10 | 9910.59 | +0.00 | +0.000% | -0.500 | No |
| 2023-11 | 9947.29 | +36.70 | +0.370% | -0.130 | No |
| 2023-12 | 9954.35 | +7.06 | +0.071% | -0.429 | No |

[Daily balances](baseline/equity.csv) · [Signals](baseline/decisions.csv) · [Monthly data](baseline/monthly.csv) · [Summary](summary.csv) · [Factor effects](effects.csv)
