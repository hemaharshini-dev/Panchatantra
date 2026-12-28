# Phase 0 · Project setup

[Wiki home](README.md) · [Glossary](glossary.md) · [Next phase](prices.md)

Imagine two students running the same experiment on different computers. How do they get the same starting conditions? They need the same instructions, tools and settings. Phase 0 prepares those three things.

## Read a command from left to right

From the project folder in PowerShell, run this safe preview.

```powershell
.\.venv\Scripts\python.exe -m panchatantra --split development
```

- `.` means start in the current folder. A **path** tells the computer where to find a file.
- `.venv\Scripts\python.exe` is the Python interpreter inside this project's private environment.
- `-m` tells Python to run a module or package by name. For our package it starts [__main__.py](../../panchatantra/__main__.py).
- `--split` is an option. Its argument, `development`, selects 2021–2023. This is the default. Add `--check-data` in Phase 1 to read prices.

## Read a setting

In [config.toml](../../config.toml), the heading `[risk]` groups related settings. In `trade_budget = 0.005`, the name on the left is the key and the number on the right is its value. A fraction of 0.005 means 0.5%. Multiply $10,000 by 0.005 to get $50. This records a planned risk allowance. The [Phase 4 replay](testing.md) uses this setting to size each purchase.

**Common mistake.** Typing 0.5 would mean 50%, or $5,000. Both numbers are valid fractions, so even a passing configuration check cannot tell which one you intended.

## Words you meet in the project

| Term | Meaning here |
|---|---|
| Repository (repo) | The project folder and its tracked history. The root is its top folder. |
| Git | Tool that records versions of project files. A commit is a saved set of changes. |
| .gitignore | Rules telling Git which untracked files to leave out, such as local datasets. |
| README / Markdown | The README is the starting guide. Markdown is the plain-text format used for these .md pages. |
| Terminal / PowerShell | The terminal is the window for commands. PowerShell interprets what you type. |
| CLI | Command-line interface. You choose an action by typing a command and options. |
| Python interpreter | The program that runs Python instructions. |
| Virtual environment (.venv) | A separate place for this project's Python tools and libraries. |
| Module / package | A module is typically one Python file. A package groups modules under one name. |
| Library / dependency | Reusable code. A library the project relies on is a dependency. |
| pip | Python's package installer. The command pip check checks installed dependency compatibility. |
| Version pinning | Recording exact library versions in requirements.txt so others can install the same versions. |
| Pandas / DataFrame | Pandas works with tables. A DataFrame is its spreadsheet-like table of rows and columns. |
| NumPy | A library for working with arrays of numbers. |
| Matplotlib | A library for drawing charts, installed for later reports. |
| Configuration / TOML | Settings stored separately from code. TOML groups named values into sections. |
| Default | The choice used when you give no override. Our default split is development. |
| Parameter / threshold | A parameter is an adjustable setting. A threshold is a cutoff such as the 80% entry vote. |
| Validation (settings) | Checking inputs before using them. For example, exit votes must be below entry votes. |
| Exception / ValueError | An error that interrupts normal processing. ValueError flags an unacceptable value. |
| pytest | The tool that discovers and runs our automated tests. |
| Assertion | A statement of what must be true. A failed assertion fails the test. |
| Smoke test | A quick check that the program starts and performs a basic task. |
| Unit test | A focused check of one small behavior, such as rejecting a negative cost. |
| Integration test | A check that components work together, such as rebuilding files and reading them through the loader. |
| Baseline | The original setup or strategy used for comparison after a change. |
| Experiment log / AI log | One records trials and outcomes. The other records AI assistance, checks and corrections. |

## Check your understanding

Run the [setup tests](../../tests/test_setup.py) with `.\.venv\Scripts\python.exe -m pytest tests/test_setup.py -q`. The option `-q` asks for a shorter summary.

<details><summary>All setup tests pass. Does that mean the strategy will make money?</summary>

No. These tests check inputs and startup behavior. They never measure investment returns.

</details>
