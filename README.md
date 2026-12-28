# Panchatantra

Rule-based EUR/USD trading simulation for the Dumroo hackathon. Phase 0 checks settings only. No market data, trading or ML is active.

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

Expect a development preview for 2021–2023, the settings, passing tests and no broken requirements. Use `--split validation` for the 2024 preview. Only explicit `--split final` selects 2025. No preview opens prices. Phase 1 will implement actual data isolation.

## Where things live

- [config.toml](config.toml) holds the simulation settings. Use 0.005 for 0.5%. Costs are basis points per side. Lookbacks count observations.
- [Configuration checks](panchatantra/config.py) reject invalid inputs. Try a copy with `--config trial.toml` to preserve the baseline.
- [Tests](tests/test_setup.py) check setup behavior. The data and reports folders are empty placeholders. Generated files there stay local.
- [Phase checklist](docs/04-phase-checklist.md) tracks progress. Update the [experiment log](docs/experiments.md) and [AI log](docs/ai-log.md) as work proceeds.

The brief lists 28 December 2026 at 19:00 IST as the deadline. At the 16:33 IST setup check about 147 minutes remained. Provisionally reserve 18:15–19:00 IST for the final run, review, demo and packaging. Revisit that estimate using measured rehearsal time. Skip ML if it would consume the reserve.
