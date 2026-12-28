# Panchatantra

**New to trading?** Start with the [Panchatantra learning wiki](docs/wiki/README.md) or look up a word in the [glossary](docs/wiki/glossary.md).

Panchatantra simulates exchanging USD for EUR at the next published ECB rate. Five votes drive decisions, and the risk rules can override a vote. No real money or external account is involved.

## Rehearsal edition

[One-page design and AI log](docs/rehearsal/Panchatantra.pdf) · [Offline demo](docs/rehearsal/demo.html) · [Live walkthrough](docs/wiki/rehearsal.md)

The Phase 7 archive contains processed July 2020–December 2024 data and saved reports. Extract it first. Use the commands below from the extracted root. Skip the data-download section when these inputs are already present. On a source-only checkout, prepare the ECB data before running the reports. The final evaluation is pending.

## Quick start on Windows

Use PowerShell with Python 3.13.3. A new environment needs package access during installation. Once dependencies and processed prices are available, tests and report generation run locally.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q -rs
.\.venv\Scripts\python.exe -m panchatantra --split validation --explain 2024-01-02
.\.venv\Scripts\python.exe -m panchatantra --split validation --report
```

Expected for the rehearsal archive: 84 passes and two raw-archive checks skipped. The January 2 signal is BUY when flat. The report prints its own new path. Expect nine trades and $9,981.16 closing cash. The saved evidence in the archive is under evidence/development and evidence/validation. The separate evidence/trial folder contains a practice change only.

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

See [settings](config.toml), the [phase checklist](docs/04-phase-checklist.md), [experiment log](docs/experiments.md) and [AI log](docs/ai-log.md). Report and explanation commands reject the final split during rehearsal.

## Phase 1 data

Source: [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html). Each price is USD per euro. These daily reference quotes support simulated fills only. The [snapshot manifest](docs/ecb-manifest.json) records original hashes, file timestamps and counts. The ZIP and XML are two formats from the same publisher.

On a fresh checkout only, download both files. Preserve existing snapshots for offline reproduction. The live archives grow over time, so compare processed hashes for the fixed window.

```powershell
Invoke-WebRequest https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip -OutFile data/raw/ecb.zip
Invoke-WebRequest https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.xml -OutFile data/raw/ecb.xml
```

Rebuild offline from both snapshots and verify the development and validation partitions.

```powershell
.\.venv\Scripts\python.exe -m panchatantra.data
.\.venv\Scripts\python.exe -m panchatantra --check-data
.\.venv\Scripts\python.exe -m panchatantra --split validation --check-data
.\.venv\Scripts\python.exe -m pytest -q
```

The [loader](panchatantra/data.py) checks the two exports against each other and the expected weekday calendar excluding TARGET holidays. No missing date is filled. Each processed CSV contains date and usd_per_eur in ascending order. The loader adds is_evaluation to distinguish 65 preceding observations for calculations from days eligible for trading. Keep final.csv closed until phase 8. This separation is enforced by the normal loader, not filesystem permissions.

## Phase 2 wallet

Run three independent examples with invented prices and the configured costs.

```powershell
.\.venv\Scripts\python.exe -m panchatantra --wallet-demo
.\.venv\Scripts\python.exe -m pytest tests/test_portfolio.py -q
```

The [wallet](panchatantra/portfolio.py) starts in USD. Call observe once per published date, then optionally queue buy or sell. The next supplied observation fills the order. A buy spends a fixed dollar amount and a sell converts all euros back. The caller must supply every date in order. The final scheduled exit can be queued on the preceding observation in Phase 4.

Cash plus euros valued at the reference rate gives current equity. A worse conversion rate on each side embeds the costs. The separate cost total explains the fills and is never deducted again. The wallet keeps balances, fills, trade IDs, reasons and closed profit or loss in memory for each run. Risk budgets are recorded for comparison. Automatic sizing, stops and halts belong to Phase 4.
