# Rehearsal evidence · December 28, 2026

Windows, Python 3.13.3. The code and config.toml come from revision 8cfed9db12cdcea3295c2a88476db3df68999192. The rehearsal adds documentation and a trial file. All 17 installed dependency pins matched [requirements.txt](../../requirements.txt). The first pip attempt could not resolve the package index. The network-enabled retry succeeded.

| Check | Observed result |
|---|---|
| Fresh environment creation | 17.86 seconds, installation separate |
| pip check | 2.04 seconds, no dependency issues |
| CLI preview | 0.28 seconds |
| Tests on the isolated copy | 14.70 seconds including launch, 84 passed, 2 skipped |
| Jan 2 explanation | 1.84 seconds baseline, 2.05 seconds trial |
| 2024 report | 3.60 seconds baseline, 3.44 seconds trial |

The archive omits the raw exports and final prices. The raw quote comparison and full archive rebuild tests therefore skipped. The manifest retains original structural metadata. The rehearsal used only warm-up, development and validation prices. The 62 CSVs, two PNGs, settings JSON and Markdown report all matched Phase 6 byte for byte. The isolated trial changed only the entry cutoff. See the [walkthrough](../wiki/rehearsal.md) for the outcomes.

## Restore the rehearsal

Extract the ZIP to a new folder. Follow [Quick start](../../README.md) from the extracted root. Compare the newly printed report with evidence/validation/report.md. Evidence/trial contains a separate practice run. SHA256SUMS.txt records each packed file except itself. Use Get-FileHash in PowerShell to check a file against its entry. The archive includes the pinned list but excludes the virtual environment, so first-time installation needs package access.

## Reserve before the 19:00 IST deadline

The report took seconds locally. Reserve 45 minutes for the full release process starting by 18:15 IST. Allow 10 minutes to enable and test the final command on fixtures and freeze inputs, 5 for the one final run and reconciliation, 15 for review and updating the handout, 10 for packaging and an extraction check and 5 for submission. This is a planning estimate. The report command currently blocks the final split. No submission or final evaluation was performed in rehearsal.
