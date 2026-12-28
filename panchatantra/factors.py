"""Five trailing measurements. Each output aligns with one input observation."""

from dataclasses import dataclass
from math import isclose, isfinite
from statistics import fmean, median, pstdev

from .data import history_size


@dataclass(frozen=True)
class Vote:
    name: str
    value: float
    operator: str
    threshold: float

    @property
    def passed(self):
        if self.operator == ">":
            return self.value > self.threshold
        if self.operator == "<":
            return self.value < self.threshold
        # Equal percentage losses may differ slightly after floating-point division.
        return self.value <= self.threshold or isclose(
            self.value, self.threshold, rel_tol=1e-12, abs_tol=1e-15)


def concentration(returns):
    losses = [max(0, -r) for r in returns]
    total = sum(losses)
    return max(losses) / total if total else 0.0


def calculate(prices, config):
    """Return a tuple of votes per price, or None while history is incomplete."""
    if not prices.index.is_monotonic_increasing or not prices.index.is_unique:
        raise ValueError("Expected unique price dates in ascending order")
    p = prices.astype(float).tolist()
    if any(not isfinite(x) or x <= 0 for x in p):
        raise ValueError("Expected positive finite prices")
    n = config["lookbacks"]
    first = history_size(config)
    returns = [b / a - 1 for a, b in zip(p, p[1:])]
    # Index i is the price date. returns[i-1] ends on that date.
    vol = [None] * len(p)
    result = [None] * len(p)
    for i in range(n["volatility"], len(p)):
        vol[i] = pstdev(returns[i - n["volatility"]:i])
        if i < first:
            continue
        result[i] = (
            Vote("Trend", p[i], ">", fmean(p[i + 1 - n["trend"]:i + 1])),
            Vote("Momentum", p[i], ">", p[i-n["momentum"]]),
            Vote("Pullback", p[i], "<", fmean(p[i + 1 - n["pullback"]:i + 1])),
            Vote("Volatility", vol[i], "<=", median(vol[i-n["volatility_history"]:i])),
            Vote("Downside concentration", concentration(returns[i-n["downside"]:i]),
                 "<=", config["rules"]["max_downside_concentration"]),
        )
    return result
