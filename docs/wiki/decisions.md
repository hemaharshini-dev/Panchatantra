# Phase 3 · How five votes become a decision

[Wiki home](README.md) · [Glossary](glossary.md) · [Next lesson](testing.md)

The [factor calculator](../../panchatantra/factors.py) measures the five conditions. The [decision engine](../../panchatantra/strategy.py) checks the score and holdings. Neither moves money. Each factor asks a yes-or-no question. Yes earns one vote. We wait for enough history before scoring.

| Factor | Question | Why ask? |
|---|---|---|
| Trend | Is today's price above its 50-observation average? | Check the longer direction |
| Momentum | Is it above the price 10 observations ago? | Check recent progress |
| Pullback | Is it below its five-observation average? | Look for a possible short-term discount |
| Volatility | Are the last five returns fluctuating no more than usual? | Avoid unusually turbulent periods |
| Downside concentration | Is the biggest loss at most half of all losses over the last ten returns? | Spot losses dominated by a single day |

A **moving average** is a rolling mean. For 1.10, 1.12 and 1.14, the three-price mean is 1.12. When 1.16 arrives, drop 1.10 and the new mean is 1.14. A price can be above a long average and below a short one.

For the last vote, losses of 0.6%, 0.2% and 0.2% add to 1%. The biggest accounts for 60%, so the vote fails. No losses pass by design. Even one tiny isolated loss can fail, which is a limitation worth testing.

| Votes | Holding only dollars | Already holding euros |
|---|---|---|
| 4 or 5 | BUY | HOLD |
| 3 | STAY OUT | HOLD |
| 0 to 2 | STAY OUT | SELL |

Four votes mean four conditions passed. They do not establish an 80% chance of profit.

## Calculate all five votes by hand

Use the invented example in [the tests](../../tests/test_decisions.py). Imagine 64 published prices of 1.00 followed by 1.10 and 1.10. The last 1.10 is today. We need 66 prices to get 65 changes. Earlier rows show UNAVAILABLE, which means we cannot score yet. A zero score would mean all five tests ran and failed.

1. **Trend** compares today's price with the mean of the last 50 prices including today. Add 48 copies of 1.00 and two of 1.10, then divide 50.20 by 50. We get 1.004. Today is higher, so add **1**. An average responds slowly to a sudden reversal.
2. **Momentum** compares today with 10 observations ago. Divide 1.10 by 1.00 and subtract 1 to get +10%. Today's price is higher, so add **1**. A tiny rise earns the same vote as a big rise. This factor can overlap with trend.
3. **Pullback** asks whether today is cheaper than the five-price mean. (1 + 1 + 1 + 1.10 + 1.10) ÷ 5 = 1.04. Today is higher, so add **0**. A dip alone would not prove a recovery is coming.
4. **Volatility** measures how much the five latest percentage changes vary. They are 0%, 0%, 0%, +10%, 0%. Their mean is 2%. The differences from that mean in percentage points are −2, −2, −2, 8, −2. Square them to remove signs and average the results. (4 + 4 + 4 + 64 + 4) ÷ 5 = 16. The square root is 4, so volatility is 4%. This is the population standard deviation. We divide by five because we are describing those five changes. Sort the previous 60 volatility readings and average the middle two. Only yesterday's window contains the jump, so the median is 0%. Today exceeds it, so add **0**. Even an upward jump can fail this test.
5. **Downside concentration** uses the latest ten changes. Ignore gains and use the size of each loss. Divide the biggest loss by the sum of losses. Here there are no losses, so we define the share as zero and add **1**. This avoids dividing by zero. A single tiny loss would score 100% concentration and fail.

**Total** = 1 + 1 + 0 + 0 + 1 = **3/5**. Stay out if holding only dollars. Hold if already invested. Neither action moves money.

**Equality matters.** Exactly matching a price average or the old price fails the first three strict comparisons. Exactly matching the volatility median or the 50% loss threshold passes. Today's volatility never enters its own comparison group.

## Replay a real development date

```powershell
.\.venv\Scripts\python.exe -m panchatantra --explain 2021-01-29
```

| Vote | Observed value | Test | Result |
|---|---:|---|---|
| Trend | 1.213600 | Above 1.212608 | Pass |
| Momentum | 1.213600 | Above 1.212300 | Pass |
| Pullback | 1.213600 | Below 1.212720 | Fail |
| Volatility | 0.215892% | At most 0.301733% | Pass |
| Downside concentration | 37.601754% | At most 50% | Pass |

On this date the score is **4/5**. The command shows both possible account states. BUY when holding only dollars, HOLD when already holding euros. These are alternatives, never two consecutive orders. The score counts printed above the example summarize the whole selected window and do not enter any decision.

## [Phase 4](testing.md) · Risk can override a vote

Imagine $10,000 of equity. A 25% allocation cap limits spending to $2,500. A 0.5% trade risk budget means we plan around a $50 loss. Those limits answer different questions. Including costs, our proposed sizing formula allows about $2,429 for a 2% stop.

At a 1.10 entry reference the stop triggers at 1.078. If the next observation is 1.06, we could lose more than $50. This is **gap risk**. The wallet records excess losses. The replay now queues automatic exits.

<details><summary>Try it · Four votes pass and we already own euros. What happens if no risk limit triggers?</summary>

HOLD. Keep the euros. The plan allows only one position at a time.

</details>
