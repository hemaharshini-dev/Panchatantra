# Phase 7 · Explain and reproduce Panchatantra

[Wiki home](README.md) · [Previous phase](validation.md) · [One-page handout](../rehearsal/Panchatantra.pdf) · [Offline demo](../rehearsal/demo.html)

A rehearsal asks whether someone starting with a new Python environment can reproduce our numbers and understand each choice. The **baseline** is the original configuration. A **trial** is a separate copy with a deliberate change. Both use the 2024 mock exam. Only Phase 8 opens the final exam.

## A 90-second walkthrough

Open demo.html in a browser. Click the next link on each screen. The following timings are speaking targets.

- **0–20 seconds.** We simulate unleveraged currency exchange. On January 2 the euro was above its longer average and its level ten observations earlier, but below its short average. Loss concentration passed. Volatility failed. Four votes requested a purchase.
- **20–45 seconds.** The wallet waited for the next quote on January 3. The $50 risk budget and 2% stop, with costs, allowed $2,428.62. On January 17 the score fell to two. We sold on January 18 for $2,417.38, losing $11.24. The new score of three kept us in dollars.
- **45–70 seconds.** Across nine trades the account lost $18.84 after $13.08 in costs. No month hit 0.5%. Cash did better. Both passive euro benchmarks lost more, partly because they held more euros. Volatility helped in both 2024 removal tests, but the sample is small.
- **70–90 seconds.** Requiring all five votes rejected the January purchase. Four trades lost $32.45. We kept the original settings. We can explain the result without claiming a profitable strategy.

## Rehearse the 15-minute live call

| Time | Show | Point to explain |
|---|---|---|
| 0–2 min | Offline demo | One decision and a loss |
| 2–5 min | [Data](../../panchatantra/data.py) and [factors](../../panchatantra/factors.py) | 65 prior observations, five trailing measurements and no future inputs |
| 5–8 min | [Decision](../../panchatantra/strategy.py), [risk](../../panchatantra/risk.py), [replay](../../panchatantra/backtest.py) and [wallet](../../panchatantra/portfolio.py) | Signal, risk override, next quote, account value |
| 8–11 min | [Report](../../panchatantra/report.py) and CSVs | Trace trade 1, the failed monthly target and both voting conventions |
| 11–14 min | Change one setting below | Explain exactly why four votes stop being enough |
| 14–15 min | Limitations and [AI log](../ai-log.md) | Daily gaps, small samples, checks and corrections |

## Make one change you can undo

Use a copy so the original entry cutoff stays at 0.80. The prepared [trial settings](../rehearsal/unanimous.toml) already contain the change. To demonstrate editing live, copy config.toml to trial.toml, change only entry from 0.80 to 1.00, save and substitute trial.toml in the last two commands.

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py -m panchatantra --split validation --explain 2024-01-02
& $py -m panchatantra --split validation --report
& $py -m panchatantra --split validation --config docs/rehearsal/unanimous.toml --explain 2024-01-02
& $py -m panchatantra --split validation --config docs/rehearsal/unanimous.toml --report
```

Read the baseline row of each separate summary.csv. The exit rule stays at two or fewer votes. Omit --config to return to the original. If asked to change code, find decide() in strategy.py. Explain how it divides the score by the available votes and compares the result with the configured cutoff. Practice changes in a disposable copy and rerun the relevant tests.

| Validation result | Original | Trial |
|---|---:|---:|
| Jan 2 when holding dollars | BUY | STAY OUT |
| First purchase | Jan 3 | Mar 15 |
| Trades | 9 | 4 |
| Costs | $13.08 | $5.80 |
| Net profit or loss | −$18.84 | −$32.45 |

**Common mistake.** Lower costs do not guarantee higher returns. The new rule changed which opportunities were taken. It saved $7.28 in fees but the net result was $13.61 worse. This is a demonstration on known data, not a fresh test.

## Questions to practice

**Why no same-day purchase?** We only know a quote after publication. The next observation separates the decision and simulated fill.

**Why did losses sometimes exceed $50?** The budget changes with equity. The stop requests an exit, but the next price can move past it. Two development trades exceeded budget. None did in validation.

**Why keep a losing strategy?** The brief rewards honest evaluation. We observed losses in both periods. Picking a winner after seeing a handful of trades risks overfitting. No claim of future profit is warranted.

**How do you check accounting?** Final cash minus starting cash must equal the sum of closed trades and separately the sum of monthly profits within one cent. Never add the two sums.

**What did AI get wrong?** The first library list missed Matplotlib. We regenerated it after installation and verified imports. We declined the proposed machine learning experiment.

<details><summary>Try it · With four passing votes and euros already held, what does the new entry rule change?</summary>

Nothing for that position. The exit cutoff is unchanged, so the score still says HOLD unless a risk override applies.

</details>
