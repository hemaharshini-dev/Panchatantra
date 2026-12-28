import csv
from pathlib import Path

import pytest

from panchatantra.__main__ import main
from panchatantra.data import ROOT, load_config, load_prices
from panchatantra.report import generate


def test_final_report_blocked_before_loading(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("Final data must not be loaded")
    monkeypatch.setattr("panchatantra.data.load_prices", forbidden)
    with pytest.raises(SystemExit) as error:
        main(["--report", "--split", "final"])
    assert error.value.code == 2


def read(path):
    with path.open(encoding="utf8") as file:
        return list(csv.DictReader(file))


@pytest.mark.skipif(not (ROOT / "processed/validation.csv").exists(), reason="Prepare ECB data")
def test_validation_window_and_accounts(tmp_path, monkeypatch):
    original = Path.read_bytes

    def guarded(path):
        assert path.name != "final.csv"
        return original(path)

    monkeypatch.setattr(Path, "read_bytes", guarded)
    frame = load_prices("validation")
    config = load_config()
    assert len(frame) == 321 and not frame.is_evaluation.iloc[:65].any()
    assert frame.is_evaluation.iloc[65:].all()
    with pytest.raises(ValueError, match="window"):
        generate(frame, config, tmp_path, split="development")
    report = generate(frame, config, tmp_path, split="validation")
    assert "Validation report" in report.read_text(encoding="utf8")
    totals = read(report.parent / "summary.csv")
    assert len(totals) == 15
    for s in totals:
        folder = report.parent / s["variant"]
        days = read(folder / "equity.csv")
        months = read(folder / "monthly.csv")
        trades = read(folder / "trades.csv")
        assert len(days) == 256 and len(months) == 12
        assert all(d["date"].startswith("2024-") for d in days)
        assert float(days[0]["cash"]) == 10000
        assert float(days[0]["units"]) == float(days[-1]["units"]) == 0
        assert sum(float(d["units"]) > 0 for d in days) == int(s["invested_days"])
        assert sum(m["hit"] == "True" for m in months) == int(s["hits"])
        for table in (months, trades):
            assert sum(float(row["pnl"]) for row in table) == pytest.approx(
                float(days[-1]["cash"]) - 10000, abs=.01)
        peak, worst = 10000, 0
        for d in days:
            equity = float(d["cash"]) + float(d["units"]) * float(d["price"])
            peak = max(peak, equity)
            worst = max(worst, 1 - equity / peak)
        assert worst == pytest.approx(float(s["drawdown"]))
