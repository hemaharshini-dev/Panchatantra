from datetime import date

import pytest

from panchatantra.config import load_config
from panchatantra.portfolio import Wallet


THU, FRI, MON, TUE = (date(2021, 1, d) for d in (7, 8, 11, 12))


@pytest.fixture
def wallet():
    w = Wallet(load_config())
    w.observe(THU, 1.09)
    return w


@pytest.mark.parametrize("price,profit", [(1.2, 100), (1.1, 0), (1.0, -100)])
def test_hand_calculation(price, profit):
    config = load_config()
    config["account"].update(spread_bps=0, slippage_bps=0)
    w = Wallet(config)
    w.observe(THU, 1.09)
    buy = w.buy(1100, 50, "entry")
    assert (w.cash, w.units) == (10000, 0)
    first = w.observe(FRI, 1.10)
    assert first.units == pytest.approx(1000)
    assert first.cash == 8900
    assert first.equity == pytest.approx(10000)
    assert first.fill.order == buy
    assert first.fill.reference == first.fill.effective == 1.1
    sell = w.sell("exit")
    assert w.cash == 8900
    last = w.observe(MON, price)
    assert last.fill.order == sell
    assert buy.trade_id == sell.trade_id == 1
    assert (buy.signal_date, sell.signal_date) == (THU, FRI)
    assert last.cash == pytest.approx(10000 + profit)
    assert w.units == w.costs == 0
    assert w.trades[0].pnl == pytest.approx(profit)
    assert w.trades[0].excess_loss == pytest.approx(max(0, -profit - 50))
    assert w.buy(100, 10, "second").trade_id == 2


@pytest.mark.parametrize("stress,c", [(False, .0003), (True, .0006)])
def test_flat_price_costs(stress, c):
    w = Wallet(load_config(), stress=stress)
    w.observe(THU, 1.09)
    w.buy(1000, 50, "entry")
    w.observe(FRI, 1.10)
    assert w.entry.effective == pytest.approx(1.1 * (1 + c))
    w.sell("exit")
    w.observe(MON, 1.10)
    loss = 1000 * (1 - (1 - c) / (1 + c))
    assert w.costs == pytest.approx(loss)
    assert w.equity == pytest.approx(10000 - loss)
    assert w.trades[0].pnl == pytest.approx(-loss)
    assert w.observe(TUE, 1.20).fill is None
    assert len(w.trades) == 1


def test_open_equity(wallet):
    wallet.buy(10000, 50, "full cash accounting test")
    wallet.observe(FRI, 1.10)
    assert wallet.cash == 0
    mark = wallet.observe(MON, 1.20)
    assert mark.equity == pytest.approx(10000 * 1.20 / (1.10 * 1.0003))
    assert not wallet.trades
    wallet.sell("close")
    wallet.observe(TUE, 1.21)
    assert wallet.units == 0
    assert wallet.trades[0].pnl == pytest.approx(wallet.cash - 10000)
    assert wallet.cash - 10000 == pytest.approx(mark.units * .11 - wallet.costs)


@pytest.mark.parametrize("amount", [-1, 0, 10001, float("nan"), float("inf")])
def test_bad_spend(wallet, amount):
    with pytest.raises(ValueError):
        wallet.buy(amount, 50, "invalid")
    assert wallet.pending is None and wallet.cash == 10000


def test_order_guards(wallet):
    with pytest.raises(ValueError):
        wallet.sell("empty")
    with pytest.raises(ValueError):
        wallet.buy(1000, -1, "invalid risk")
    order = wallet.buy(1000, 50, "valid")
    with pytest.raises(ValueError):
        wallet.buy(500, 50, "duplicate")
    assert wallet.pending == order
    wallet.observe(FRI, 1.10)
    with pytest.raises(ValueError):
        wallet.buy(500, 50, "already invested")
    wallet.sell("close")
    with pytest.raises(ValueError):
        wallet.sell("duplicate")


@pytest.mark.parametrize("day,price", [(THU, 1), (FRI, 0), (FRI, -1), (FRI, float("nan"))])
def test_bad_quote_preserves_pending_order(wallet, day, price):
    order = wallet.buy(1000, 50, "valid")
    with pytest.raises(ValueError):
        wallet.observe(day, price)
    assert wallet.pending == order
    assert len(wallet.history) == 1
    assert wallet.cash == 10000
