import csv
import io
from datetime import date
from zipfile import ZipFile

import pytest

from panchatantra.backtest import replay, simulate
from panchatantra.config import load_config
from panchatantra.data import ROOT, load_prices
from panchatantra.factors import Vote
from panchatantra.risk import buy_size


def run(prices, scores, **risk):
    config = load_config()
    config["risk"].update(risk)
    dates = [date(2021, 1, 28), date(2021, 1, 29)] + [date(2021, 2, i) for i in range(1, 6)]
    return simulate([(dates[i], price, tuple(Vote(str(j), j, "<", scores[i])
                                             for j in range(5)))
                     for i, price in enumerate(prices)], config)


@pytest.mark.parametrize("cash,cap,expected", [
    (10000, .25, 2428.6199864), (10000, .1, 1000), (800, .25, 800), (0, .25, 0)])
def test_size(cash, cap, expected):
    limits = load_config()["risk"]
    limits["allocation_cap"] = cap
    spend, budget = buy_size(10000, cash, .0003, limits)
    assert spend == pytest.approx(expected)
    assert budget == 50
    assert spend * (1 - .98 * .9997 / 1.0003) <= budget + 1e-10


def test_gap_and_reentry():
    result = run([1, 1, .98, .94, 1, 1], [4, 5, 5, 5, 5, 5])
    first, second = result.wallet.trades
    assert result.days[2].signal.action == "HOLD"
    assert result.days[2].reasons == ("trade stop",)
    assert first.entry.day == date(2021, 1, 29)
    assert first.exit.order.signal_date == date(2021, 2, 1)
    assert first.exit.reference == .94
    assert first.excess_loss == pytest.approx(-first.pnl - 50)
    assert first.excess_loss > 0 and second.entry.day > first.exit.day


def test_halt_stays_latched_and_preserves_reasons():
    result = run([1, 1, .75, 1.1, 1, 1], [5, 5, 0, 5, 5, 5])
    assert result.days[2].reasons == ("drawdown halt", "trade stop", "score exit")
    assert len(result.wallet.trades) == 1
    assert result.days[3].drawdown == 0
    assert all(d.halted and not d.queued for d in result.days[3:])
    assert result.days[-1].balance.cash == result.days[3].balance.cash


@pytest.mark.parametrize("score", [1, 5])
def test_single_exit_and_final_revaluation(score):
    r = run([1, 1, .75], [4, score, 5])
    assert len(r.wallet.trades) == 1
    assert "scheduled liquidation" in r.days[1].reasons
    assert ("score exit" in r.days[1].reasons) == (score == 1)
    assert r.days[-1].halted and r.days[-1].drawdown > .05
    assert r.wallet.cash == pytest.approx(10000 + r.wallet.trades[0].pnl)
    assert not r.wallet.pending and not r.wallet.units


def test_no_last_day_buy():
    r = run([1, 1, 1], [0, 5, 5])
    assert not r.wallet.trades
    assert r.days[-2].reasons == ("too late to enter",)
    assert r.wallet.cash == 10000


@pytest.mark.skipif(not (ROOT / "raw/ecb.zip").exists(), reason="Download ECB archive first")
def test_development_ledger(tmp_path):
    config = load_config()
    result = replay(load_prices(), config)
    result.save(tmp_path / "first.json")
    replay(load_prices(), config).save(tmp_path / "second.json")
    assert (tmp_path / "first.json").read_bytes() == (tmp_path / "second.json").read_bytes()
    assert len(result.days) == 770
    for previous, current in zip(result.days, result.days[1:]):
        fill = current.balance.fill
        assert (fill.order if fill else None) == previous.queued
    w = result.wallet
    assert w.cash == pytest.approx(w.initial + sum(t.pnl for t in w.trades))
    assert w.cash == pytest.approx(w.initial - w.costs + sum(
        t.entry.units * (t.exit.reference - t.entry.reference) for t in w.trades))
    with ZipFile(ROOT / "raw/ecb.zip") as archive:
        rows = csv.DictReader(io.StringIO(archive.read("eurofxref-hist.csv").decode("utf-8-sig")))
        raw = {row["Date"]: float(row["USD"]) for row in rows if "2021" <= row["Date"][:4] <= "2023"}
    for t in w.trades:
        for fill in (t.entry, t.exit):
            assert fill.reference == raw[str(fill.day)]
            assert fill.order.signal_date < fill.day
