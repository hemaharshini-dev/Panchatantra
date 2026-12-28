import csv
from datetime import date

import pytest

from panchatantra.data import ROOT, load_config, load_prices
from panchatantra.factors import Vote
from panchatantra.report import generate, monthly, omit, passive, summary


def example(last=1.005, fraction=1):
    config = load_config()
    config["account"].update(spread_bps=0, slippage_bps=0)
    rows = [(date(2021, 1, 4), 1, None), (date(2021, 1, 5), 1, None),
            (date(2021, 2, 1), 1.02, None), (date(2021, 3, 1), 1, None),
            (date(2021, 3, 2), last, None)]
    result = passive(rows, config, fraction)
    months = list(monthly(result.days, 10000, .005))
    return result, months


def test_month_without_fills_and_unrealized_gain():
    result, months = example()
    assert not result.days[2].balance.fill and not result.days[2].queued
    assert months[1]["pnl"] == 200
    assert months[2]["pnl"] == pytest.approx(-150)
    assert months[2]["net_return"] == pytest.approx(-150/10200)
    s = summary("passive100", result, months)
    assert s["avg_loss"] is None and s["win_rate"] == 1


def test_exact_target():
    result, _ = example()
    result.days = [result.days[0], result.days[-1]]
    months = list(monthly(result.days, 10000, .005))
    assert months[-1]["hit"] and months[-1]["gap_pp"] == pytest.approx(0)


@pytest.mark.parametrize("fraction,rate", [(0, None), (1, 0)])
def test_empty_and_even(fraction, rate):
    result, months = example(last=1, fraction=fraction)
    s = summary("benchmark", result, months)
    assert s["win_rate"] == rate and s["avg_win"] is None
    if fraction == 0:
        assert s["drawdown"] == s["hits"] == 0


def test_reconciliation_rejects_mismatch():
    result, months = example()
    months[0]["pnl"] += .02
    with pytest.raises(ValueError, match="Unreconciled"):
        summary("bad", result, months)


@pytest.mark.parametrize("removed", range(5))
def test_omitted_vote_has_no_influence(removed):
    def reduced(value):
        votes = tuple(Vote(str(i), value if i == removed else 1, ">", 0) for i in range(5))
        return omit([(date.today(), 1, votes)], str(removed))
    assert reduced(-1) == reduced(1)
    assert len(reduced(1)[0][2]) == 4


def read(path):
    with path.open(encoding="utf8") as source:
        return list(csv.DictReader(source))


@pytest.mark.skipif(not (ROOT / "processed/development.csv").exists(), reason="Prepare ECB data first")
def test_all_exports(tmp_path):
    config = load_config()
    report = generate(load_prices(), config, tmp_path)
    root = report.parent
    totals = read(root / "summary.csv")
    assert len(totals) == 15 and len(read(root / "effects.csv")) == 10
    assert totals[2]["win_rate"] == "N/A"
    for s in totals:
        folder = root / s["variant"]
        days = read(folder / "equity.csv")
        decisions = read(folder / "decisions.csv")
        trades = read(folder / "trades.csv")
        months = read(folder / "monthly.csv")
        assert len(days) == len(decisions) == 770 and len(months) == 36
        assert len(trades) == int(s["trades"])
        for table in (trades, months):
            assert sum(float(row["pnl"]) for row in table) == pytest.approx(float(s["pnl"]), abs=.01)
        assert float(days[-1]["cash"]) - 10000 == pytest.approx(float(s["pnl"]), abs=.01)
        assert float(s["costs"]) == pytest.approx(sum(
            float(t["buy_cost"]) + float(t["sell_cost"]) for t in trades))
        if s["variant"].startswith("passive"):
            assert trades[0]["buy_date"] == days[1]["date"]
            assert trades[0]["sell_date"] == days[-1]["date"]
        if "_no_" in s["variant"]:
            assert s["variant"].split("_no_")[1] + "_passed" not in decisions[0]
    assert all((root / file).stat().st_size for file in ["equity.png", "monthly.png", "report.md"])
