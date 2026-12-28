# Panchatantra

Rule-based EUR/USD trading simulation for the Dumroo hackathon. Phase 1 prepares and verifies ECB daily reference prices. No trades or ML yet.

## Run on Windows

From the repository root in PowerShell, use Python 3.13 (tested with 3.13.3). For a new checkout, create the isolated environment and install dependencies once.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For the existing environment, start here. No activation is needed.

```powershell
.\.venv\Scripts\python.exe -m panchatantra
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pip check
```

Expect a development preview for 2021–2023, the settings, passing tests and no broken requirements. Use `--split validation` for the 2024 preview. Only explicit `--split final` selects 2025. No preview opens prices.

## Where things live

- [config.toml](config.toml) holds the simulation settings. Use 0.005 for 0.5%. Costs are basis points per side. Lookbacks count observations.
- [Configuration checks](panchatantra/config.py) reject invalid inputs. Try a copy with `--config trial.toml` to preserve the baseline.
- [Tests](tests/test_setup.py) check setup behavior. [Data tests](tests/test_data.py) include an offline rebuild after downloading and preparing the exports. Generated files there stay local.
- [Phase checklist](docs/04-phase-checklist.md) tracks progress. Update the [experiment log](docs/experiments.md) and [AI log](docs/ai-log.md) as work proceeds.

The brief lists 28 December 2026 at 19:00 IST as the deadline. At the 16:33 IST setup check about 147 minutes remained. Provisionally reserve 18:15–19:00 IST for the final run, review, demo and packaging. Revisit that estimate using measured rehearsal time. Skip ML if it would consume the reserve.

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
