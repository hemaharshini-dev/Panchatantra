"""Fully funded EUR/USD wallet. The caller supplies observations in time order."""

from dataclasses import dataclass
from datetime import date
from math import isfinite


def positive(value, label):
    if isinstance(value, bool) or not isfinite(value) or value <= 0:
        raise ValueError(f"{label} must be positive and finite")


@dataclass(frozen=True)
class Order:
    trade_id: int
    side: str
    signal_date: date
    reason: str
    spend: float = 0
    risk_budget: float = 0


@dataclass(frozen=True)
class Fill:
    order: Order
    day: date
    reference: float
    effective: float
    units: float
    dollars: float
    cost: float


@dataclass(frozen=True)
class Trade:
    entry: Fill
    exit: Fill

    @property
    def pnl(self):
        return self.exit.dollars - self.entry.dollars

    @property
    def excess_loss(self):
        return max(0, -self.pnl - self.entry.order.risk_budget)


@dataclass(frozen=True)
class Balance:
    day: date
    reference: float
    cash: float
    units: float
    equity: float
    fill: Fill | None


class Wallet:
    def __init__(self, config, *, stress=False):
        account = config["account"]
        self.cash = self.initial = account["initial_usd"]
        positive(self.initial, "Starting cash")
        bps = account["spread_bps"] + account["slippage_bps"]
        self.rate = bps * (account["stress_multiplier"] if stress else 1) / 10000
        if not 0 <= self.rate < 1:
            raise ValueError("Invalid execution cost")
        self.pending: Order | None = None
        self.entry: Fill | None = None
        self.trades: list[Trade] = []
        self.history: list[Balance] = []
        self.costs = 0.0

    @property
    def units(self):
        return self.entry.units if self.entry else 0.0

    @property
    def equity(self):
        return self.history[-1].equity if self.history else self.initial

    def _signal_day(self):
        if not self.history:
            raise ValueError("Observe a price before placing an order")
        if self.pending:
            raise ValueError("An order is already pending")
        return self.history[-1].day

    def buy(self, spend, risk_budget, reason):
        day = self._signal_day()
        positive(spend, "Spend")
        positive(risk_budget, "Risk budget")
        if self.entry or spend > self.cash:
            raise ValueError("Buy requires a flat position and sufficient cash")
        self.pending = Order(len(self.trades) + 1, "BUY", day, reason, spend, risk_budget)
        return self.pending

    def sell(self, reason):
        day = self._signal_day()
        if not self.entry:
            raise ValueError("No EUR to sell")
        self.pending = Order(self.entry.order.trade_id, "SELL", day, reason)
        return self.pending

    def observe(self, day: date, price: float) -> Balance:
        """Fill one queued order at the next supplied quote, then mark the wallet."""
        if self.history and day <= self.history[-1].day:
            raise ValueError("Observation dates must increase")
        positive(price, "Price")
        order = self.pending
        fill = None
        if order:
            buying = order.side == "BUY"
            effective = price * (1 + self.rate if buying else 1 - self.rate)
            positive(effective, "Effective price")
            units = order.spend / effective if buying else self.units
            positive(units, "EUR units")
            dollars = order.spend if buying else units * effective
            positive(dollars, "Fill value")
            # Cost is already reflected in the effective price.
            fill = Fill(order, day, price, effective, units, dollars, units * price * self.rate)
            if buying:
                self.cash -= dollars
                self.entry = fill
            else:
                self.cash += dollars
                self.trades.append(Trade(self.entry, fill))
                self.entry = None
            self.costs += fill.cost
            self.pending = None
        balance = Balance(day, price, self.cash, self.units,
                          self.cash + self.units * price, fill)
        self.history.append(balance)
        return balance


def demo(config):
    """Show the effect of costs at three invented exit prices."""
    print("Synthetic wallet demo | USD 1,100 spend | 1.10 buy reference")
    for exit_price in (1.20, 1.10, 1.00):
        wallet = Wallet(config)
        wallet.observe(date(2021, 1, 7), 1.09)
        wallet.buy(1100, wallet.cash * config["risk"]["trade_budget"], "Demo entry")
        wallet.observe(date(2021, 1, 8), 1.10)
        wallet.sell("Demo exit")
        wallet.observe(date(2021, 1, 11), exit_price)
        print(f"Sell {exit_price:.2f} | costs ${wallet.costs:.2f} | "
              f"net P&L ${wallet.trades[0].pnl:+.2f} | cash ${wallet.cash:,.2f}")
