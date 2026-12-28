"""Convert eligible votes into a signal without placing orders."""

from collections import Counter
from dataclasses import dataclass

from .factors import calculate


@dataclass(frozen=True)
class Decision:
    action: str
    score: int | None
    reason: str


def decide(votes, invested, config):
    if not votes:
        return Decision("UNAVAILABLE", None, "Insufficient history. No order.")
    score = sum(v.passed for v in votes)
    share = score / len(votes)
    rules = config["rules"]
    if invested:
        action = "SELL" if share <= rules["exit"] else "HOLD"
        state = f"holding EUR, sell at or below {rules['exit']:.0%}"
    else:
        action = "BUY" if share >= rules["entry"] else "STAY OUT"
        state = f"holding USD only, buy at or above {rules['entry']:.0%}"
    failed = ", ".join(v.name for v in votes if not v.passed) or "none"
    return Decision(action, score, f"{score}/{len(votes)} passed, {state}. Failed: {failed}.")


def preview(frame, config, day):
    rows = calculate(frame.usd_per_eur, config)
    eligible = {str(d.date()): votes for d, votes, active in
                zip(frame.index, rows, frame.is_evaluation) if active}
    if day not in eligible:
        raise ValueError("Choose a published evaluation date in the selected window")
    counts = Counter(decide(v, False, config).score for v in eligible.values())
    print("Score counts across evaluation dates:", dict(counts))
    print(f"{day} | No orders placed")
    for v in eligible[day] or ():
        fmt = ".6%" if v.operator == "<=" else ".6f"
        print(f"{v.name}: {v.value:{fmt}} {v.operator} {v.threshold:{fmt}} "
              f"{'PASS' if v.passed else 'FAIL'}")
    for invested in (False, True):
        d = decide(eligible[day], invested, config)
        print(f"{d.action} | {d.reason}")
