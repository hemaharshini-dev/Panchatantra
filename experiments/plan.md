# Before Phase 8 · rule experiments

Both periods have already been examined. These are exploratory comparisons. Preserve the original configuration and implementation. Use only the rehearsal copy of warm-up, development and validation prices. No final or raw archive access.

Compare the original with seven fixed alternatives. Each retains five votes and the same risk, sizing and execution logic.

1. Faster exit at three votes. Test whether we give back gains by waiting for two.
2. Slower exit at one vote. Test whether fewer exits and re-entries save fees.
3. Replace ten-observation momentum with a ten-observation decline. Test buying temporary weakness rather than rewarding strength twice.
4. Replace momentum with a one-day rise. Test early recovery during a dip.
5. Replace trend with a below-average vote. Test buying longer dips instead of following the trend.
6. Replace the pullback with an above-average vote. Test a consistent direction across the three price votes.
7. Replace the momentum vote with a rising 10-observation moving average compared with its level five observations ago. Test smoothing short-lived price changes.

Report every variant, first with ordinary costs, then doubled. Look for gains after costs in both windows, count profitable calendar years and check drawdowns, risk breaches and profit after subtracting the single best trade in each window. The latter is a simple concentration diagnostic, not a simulation of skipping that trade. Keep version 1 as the official baseline. Do not optimize thresholds on the results.

## Second question recorded after the first seven alternatives

No first-round variant was positive in both periods. In a separate exploratory round, leave all measurements and exits unchanged. Test whether any one of the five conditions should be mandatory for a purchase, then test the two previously discussed entry safeguards together (pullback and low volatility), with and without a positive long trend. A purchase still needs at least four passes. Use the same checks. These are additional comparisons on already known samples, not independent confirmations. Stop after these seven entry checks.

## Results and decision

Run `python -m experiments.compare` from the project root using the prepared rehearsal inputs. The script only requests development and validation. The [recorded results](comparison.csv) include both cost levels. Rates are fractions. The year columns use monthly dollar changes, so development years share a wallet. Validation restarts at $10,000. Run this script separately from any other backtest because it temporarily substitutes a decision function for the entry checks.

| Change | 2021–23 net USD | 2024 net USD | 2021–23 doubled costs | 2024 doubled costs |
|---|---:|---:|---:|---:|
| baseline | -45.65 | -18.84 | -85.14 | -31.02 |
| early_exit | -81.04 | -13.85 | -145.97 | -41.71 |
| late_exit | -115.69 | -7.98 | -137.56 | -14.83 |
| ten_day_dip | +0.96 | -87.60 | -76.64 | -104.78 |
| one_day_rise | -45.25 | -76.25 | -111.39 | -92.36 |
| long_dip | -24.14 | +36.08 | -98.04 | +13.77 |
| breakout | -137.89 | -21.91 | -188.34 | -43.87 |
| rising_average | +57.34 | -71.84 | +13.14 | -83.87 |
| need_trend | -29.87 | -36.14 | -61.42 | -44.99 |
| need_momentum | +6.82 | -18.84 | -30.12 | -31.02 |
| need_pullback | -61.41 | -4.11 | -97.60 | -16.73 |
| need_volatility | -9.96 | -29.24 | -50.60 | -39.71 |
| need_concentration | -62.85 | -18.84 | -101.79 | -31.02 |
| quiet_dip | -12.45 | -15.61 | -50.19 | -25.06 |
| quiet_uptrend_dip | +22.51 | -53.80 | -5.04 | -59.33 |

No alternative made money in both periods. Keep the original baseline. The quiet_dip rule requires both a five-price discount and volatility at or below its usual median before buying. It reduced losses and drawdown in both periods but missed every monthly target. The long_dip rule reverses the 50-price trend comparison. Its $36.08 validation gain falls to $1.48 after subtracting the best trade, and the development result was negative. A positive year here does not justify changing the official rules.

Checked all 60 replays against monthly and trade totals. The original baseline's eight CSVs matched the earlier reports byte for byte. All testing used the isolated rehearsal prices through 2024.
