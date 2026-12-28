# System plan | From a daily quote to a trade

All numbers are proposed simulation defaults. Record changes before final evaluation. Use Python, pandas, pytest, matplotlib and a command-line runner. Keep parameters in TOML so a finalist can change a threshold without editing accounting code.

## Data contract

Download the historical CSV ZIP from the [ECB daily table](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html). If needed export daily USD per EUR from [ECB EXR](https://data.ecb.europa.eu/data/datasets/EXR), series EXR.D.USD.EUR.SP00.A. Save source URL, retrieval time, file hash, units, first and last date and row counts by year. Retain the original locally.

Normalize to ascending unique date and positive finite USD per EUR price P. Filter July 2020 through December 2025. Reject conflicting duplicates, missing USD on a published row or incomplete years. Investigate long gaps against publication dates. Skip nonpublication days without filling prices. Use observation counts for indicators and calendar months for reporting.

## Five equal votes

The rule-based system has no training step. Historical prices provide inputs to fixed formulas and a way to replay past decisions. A score of 4/5 means four conditions passed. It gives no probability of profit.

At publication t, compute simple returns r = P / previous P − 1. Windows include t unless marked prior. Each vote is 1 if its condition passes and 0 otherwise. Require complete windows including 60 previous five-return volatility values. Missing history blocks entry.

| Vote | Pass condition | Why test it | Failure mode |
|---|---|---|---|
| Trend | P above its 50-observation mean | Prefer sustained euro strength | Slow after reversals |
| Momentum | P above P from 10 observations ago | Detect more recent strength | Can duplicate trend |
| Pullback | P below its 5-observation mean | Seek a cheaper entry in a rising market | Declines may continue |
| Volatility | Population standard deviation of last 5 returns at or below median of prior 60 such deviations | Avoid unusually turbulent periods | Can miss strong rallies |
| Downside concentration | Largest daily loss in last 10 returns at most half of total losses in that window | Distinguish scattered small declines from one shock | One tiny loss can fail the test |

The fifth vote is our tie-break proposal. Imagine two paths with equal cumulative losses. One has a single abrupt fall, the other several smaller declines. We want to test whether avoiding the former improves drawdown. Use loss = max(−r, 0), pass if total loss is zero. Losses of 0.6%, 0.2% and 0.2% fail at 60%. This is a proposed construction without a claim of novelty.

## State and execution

1. Start each evaluation flat with USD 10,000. Execute yesterday's queued order at today's reference price with costs. Record both dates. No borrowing, pyramiding, shorting or interest on either balance.
2. Mark equity as USD cash plus EUR units × P. Track the running peak including initial capital. Check overall risk first, then trade risk, then score. Allow only one pending order.
3. Flat and eligible with at least 80% passing votes queues BUY. Invested with at most 40% queues SELL. Otherwise issue no order. With five votes these cutoffs are 4 and 2. Log the votes, raw values, score, position, decision, override and reason even on quiet days.
4. Use a predeclared end date. Suppress buys that would fill on the last observation. Liquidate remaining EUR there once with costs as a scheduled exit, mark final equity and log the reason. Never execute a fresh signal at the price used to generate it.

## Costs and risk

- Assume 2 basis points for spread and 1 for slippage per side. One basis point is 0.01%. With c = 0.0003 buy at P × (1+c) and sell at P × (1−c). No separate commission. Model a fully funded currency balance without broker rollover. Stress at 6 basis points per side.
- At signal time budget 0.5% of equity per trade. Plan a 2% adverse reference move. Set dollar spend to the smaller of 25% of equity, available cash and budget divided by [1 − 0.98 × (1−c)/(1+c)]. At fill, units equal spend divided by effective buy price. Keep fractional units and round for display only.
- With USD 10,000 the budget is USD 50 and spend is about USD 2,429. A fill at reference 1.1000 triggers an exit signal at or below 1.0780. If the next price is 1.0600 the actual loss exceeds USD 50. Record the excess. Daily observations cannot guarantee a maximum realized loss.
- At 5% drawdown from peak, latch a halt for the remainder of that evaluation and queue full liquidation if invested. Report any overshoot, including on scheduled liquidation. A trade stop alone allows a new signal on a later observation. Never erase losses by clipping equity.
- Monthly target is +0.5% net. Report hits and misses even for inactive months. It is a reporting threshold only.

Example decision with votes [1,1,0,1,1] while flat gives 4/5. Queue a buy even though the pullback vote failed. The same votes while invested give HOLD unless a risk rule overrides. The demo must use a real logged example or clearly label a synthetic fixture.
