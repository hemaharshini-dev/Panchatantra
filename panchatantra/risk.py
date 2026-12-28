"""Risk limits applied to the wallet after each published quote."""

from dataclasses import dataclass


def buy_size(equity, cash, rate, risk):
    """Return permitted USD spend and the original USD loss budget."""
    budget = equity * risk["trade_budget"]
    # Loss fraction if sold exactly at the reference stop, including both fills.
    loss_fraction = (risk["stop_loss"] * (1 - rate) + 2 * rate) / (1 + rate)
    return max(0, min(cash, equity * risk["allocation_cap"], budget / loss_fraction)), budget


@dataclass
class Risk:
    peak: float
    halted: bool = False
    drawdown: float = 0
    stop: float | None = None

    def update(self, wallet, limits):
        self.peak = max(self.peak, wallet.equity)
        self.drawdown = (self.peak - wallet.equity) / self.peak
        self.halted |= self.drawdown >= limits["drawdown_halt"]
        self.stop = (wallet.entry.reference * (1 - limits["stop_loss"])
                     if wallet.entry else None)
        reasons = []
        if self.halted:
            reasons.append("drawdown halt")
        if self.stop is not None and wallet.history[-1].reference <= self.stop:
            reasons.append("trade stop")
        return reasons
