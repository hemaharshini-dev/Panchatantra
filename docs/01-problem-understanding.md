# Panchatantra | What the judges need to see

[Original two-page brief](../Dumroo-Hackathon-1-Trading-Decision-System.pdf) · Dumroo Hackathon 2026 · Finance problem 1 · 27 December 7 PM to 28 December 7 PM IST, 2026.

The central question is whether someone can reconstruct a decision using only information available at the time, then check what happened after costs. A losing trade can demonstrate that well. A profitable chart alone cannot show whether five factors contributed or future prices leaked into decisions.

## Requirements and evidence

Page 1 defines the system. Page 2 defines scoring and submission. The evidence column is our proposed way to satisfy each category.

| Category | Points | Required work | Evidence to show |
|---|---:|---|---|
| Decisions and factors | 25 | Choose five factors, justify each, combine into buy, sell or stay out and explain each trade | One dated decision with all votes, position before and after, and five comparisons removing one factor at a time |
| Backtest | 25 | One product from stocks, options, futures or forex in one market. At least two years of daily observations, costs and an unseen final period | Source manifest, split dates, net monthly profit, win rate, largest drawdown and target scorecard |
| Code | 20 | Working code with setup instructions | Clean offline rerun, small tested modules and one configuration file |
| Risk | 15 | Define entry, exit, position sizing, a daily, weekly or monthly profit target and maximum losses per trade and overall | Sizing example, limit events, observed worst losses and any breaches |
| Demo and explanation | 15 | Short demo plus one page on design, limitations, omissions, reasons and AI use | Replay a trade and a rejected entry, show final results and document AI mistakes and corrections |

Use only historical or simulated data. No real money. Missing the profit target carries no penalty when testing is honest and explained. An original factor with its origin explained can break a tie but earns no extra points. Finalists must explain the code and make a small live change in a 15-minute call.

## Decisions the brief leaves open

The agreed first release uses fixed rules. The brief does not require machine learning. See the [phase checklist](04-phase-checklist.md) for the order of work and the conditions for even considering an ML experiment. All prices, targets, lookback windows and costs in examples are design assumptions unless identified as observed data.

The [system plan](02-system-plan.md) proposes unleveraged conversion between USD and EUR on the EUR/USD spot market. BUY converts some dollars into euros. SELL converts held euros back to dollars. STAY OUT while invested means no new order, recorded as HOLD in the position log. Short selling is unnecessary. The proposed target measures performance without forcing trades to meet a quota.

The [build and validation plan](03-build-and-validation.md) uses five complete years plus warm-up. Only the last year is the final test. The two-year minimum applies to the overall history under this interpretation. Data checks may inspect dates and schema, but the final period's returns and charts stay hidden during development.

## Research behind the choices

- The [ECB reference-rate archive](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) quotes currencies per euro and discourages transactional use. One daily observation supports a transparent conversion simulation. It cannot reveal intraday stops, executable spreads or the path between observations.
- [Moskowitz, Ooi and Pedersen](https://www.aqr.com/insights/research/journal-article/time-series-momentum) report return persistence across futures and forwards. This motivates checking trend. Their markets and horizons differ from this strategy. Every window below is a hypothesis.
- [Time-series validation guidance](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) explains why random folds can train on the future. Use calendar boundaries and earlier prices for warm-up. [Bailey and coauthors](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2326253) highlight the risk of selecting a lucky backtest from many trials. Keep an experiment log and freeze rules before the final run.
- [QuantConnect's slippage documentation](https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/slippage/key-concepts) distinguishes expected and actual fills. Model adverse execution on both sides and stress the assumption. The chosen costs are illustrative, with no claim about a broker's rates.

Even a strong result covers only one currency pair and a limited sample. Several votes share price history. Removing one measures its incremental effect under these rules, without establishing causality or future profitability.
