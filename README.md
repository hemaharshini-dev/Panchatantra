# Panchatantra

**New to trading?** Start with the [Panchatantra learning wiki](docs/wiki/README.md) or look up a word in the [glossary](docs/wiki/glossary.md).

Panchatantra simulates exchanging USD for EUR at the next published ECB rate. Five votes drive decisions, and the risk rules can override a vote. No real money or external account is involved.

## Submission guide

1. [Design, limitations and AI log](Design.pdf) — one page.
2. [Backtest report](Backtest.pdf) — results, target comparison, benchmarks, factor tests and exploratory appendix.
3. [Demo](Demo.html) — extract first and open in a modern browser. Follow one 2024 trade, change the decision threshold and review 2025. The demo presents saved outputs and runs offline.
4. Inspect [development](evidence/development/report.md), [validation](evidence/validation/report.md) and [final](evidence/final/report.md) separately. Each starts at USD 10,000. The final year earned USD 68.11 after costs. Passive 25% EUR earned USD 350.51.
5. [Additional experiments](experiments/plan.md) cover 2021–24 only. [Final wiki](docs/wiki/final.md) explains the numbers. Earlier phase documents describe what was known at each stage.

## Quick start on Windows

Extract the whole ZIP first. In PowerShell change to the extracted folder containing this README. Use Python 3.13.3. Installation needs package access. Raw snapshots and prepared data are included in the ZIP. Tests and commands work locally after installation.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m panchatantra --split validation --explain 2024-01-02
.\.venv\Scripts\python.exe -m panchatantra --split validation --report
```

Expect 89 tests passing with the included snapshots, BUY when holding only dollars on January 2 and USD 9,981.16 validation closing cash. For a live change use the [validation walkthrough](docs/wiki/rehearsal.md). No account, key or live broker is required.

## Reproduction and audit

The official result is saved in evidence/final. [Frozen inputs](docs/freeze.json) were recorded before evaluation and [output fingerprints](evidence/final-checksums.json) afterward. The final command verifies the locked code, configuration and data manifest. For independent reproduction only, run `.\.venv\Scripts\python.exe -m panchatantra --split final --final-evaluation`. This creates a new local report under reports/final. It cannot replace the archived evidence or provide another unseen test. The test suite uses a 2024 fixture to exercise that command.

To reproduce the 60 exploratory runs separately use `.\.venv\Scripts\python.exe -m experiments.compare`. These runs include the baseline and 14 alternatives at two cost levels on two known periods. The rehearsal trial is separate. See [AI log](docs/ai-log.md) and [experiment log](docs/experiments.md).

## Command guide

Run `.\.venv\Scripts\python.exe -m panchatantra` for the configuration preview. Append one option from this table.

| Option | Result |
|---|---|
| `--check-data` | Check the selected local prices |
| `--wallet-demo` | Three invented examples |
| `--explain 2021-01-29` | Inspect the votes for one published development date |
| `--backtest` | Refresh the development ledger |
| `--report` | Generate a development report, charts and CSVs for all 15 variants |
| `--split validation --report` | Repeat on 2024 in a new timestamped folder |
| `--split validation --config docs/rehearsal/unanimous.toml --report` | Practice requiring all five votes |

See [settings](config.toml), the [phase checklist](docs/04-phase-checklist.md), [experiment log](docs/experiments.md) and [AI log](docs/ai-log.md). The ordinary report and explanation commands reject the final split.

## Phase 1 data

Source: [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html). Each price is USD per euro. These daily reference quotes support simulated fills only. The [snapshot manifest](docs/ecb-manifest.json) records original hashes, file timestamps and counts. The ZIP and XML are two formats from the same publisher.

Only if the data folders are empty, download both files. Preserve existing snapshots for offline reproduction. The live archives grow over time, so compare processed hashes for the fixed window.

```powershell
Invoke-WebRequest https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip -OutFile data/raw/ecb.zip
Invoke-WebRequest https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.xml -OutFile data/raw/ecb.xml
```

For an empty processed folder, rebuild offline from both snapshots and verify the development and validation partitions.

```powershell
.\.venv\Scripts\python.exe -m panchatantra.data
.\.venv\Scripts\python.exe -m panchatantra --check-data
.\.venv\Scripts\python.exe -m panchatantra --split validation --check-data
.\.venv\Scripts\python.exe -m pytest -q
```

The [loader](panchatantra/data.py) checks the two exports against each other and the expected weekday calendar excluding TARGET holidays. No missing date is filled. Each processed CSV contains date and usd_per_eur in ascending order. The loader adds is_evaluation to distinguish 65 preceding observations for calculations from days eligible for trading. The project used only the final partition for the Phase 8 holdout period, with earlier prices supplying indicator history.

## Phase 2 wallet

Run three independent examples with invented prices and the configured costs.

```powershell
.\.venv\Scripts\python.exe -m panchatantra --wallet-demo
.\.venv\Scripts\python.exe -m pytest tests/test_portfolio.py -q
```

The [wallet](panchatantra/portfolio.py) starts in USD. Call observe once per published date, then optionally queue buy or sell. The next supplied observation fills the order. A buy spends a fixed dollar amount and a sell converts all euros back. The caller must supply every date in order. The final scheduled exit can be queued on the preceding observation in Phase 4.

Cash plus euros valued at the reference rate gives current equity. A worse conversion rate on each side embeds the costs. The separate cost total explains the fills and is never deducted again. The wallet keeps balances, fills, trade IDs, reasons and closed profit or loss in memory for each run. Risk budgets are recorded for comparison. Automatic sizing, stops and halts belong to Phase 4.
