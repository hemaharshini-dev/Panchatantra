import numpy as np
import pandas as pd
import pytest

from panchatantra.config import load_config
from panchatantra.data import ROOT, load_prices
from panchatantra.factors import Vote, calculate, concentration
from panchatantra.strategy import decide


def test_complete_score_by_hand():
    # 64 unchanged prices, then a jump and one more unchanged price.
    config = load_config()
    rows = calculate(pd.Series([1.0] * 64 + [1.1, 1.1]), config)
    assert rows[:-1] == [None] * 65
    assert decide(rows[64], False, config).action == "UNAVAILABLE"
    votes = rows[-1]
    assert [v.threshold for v in votes] == pytest.approx([1.004, 1, 1.04, 0, .5])
    assert [v.value for v in votes] == pytest.approx([1.1, 1.1, 1.1, .04, 0])
    assert [v.passed for v in votes] == [True, True, False, False, True]
    assert decide(votes, False, config).score == 3


def test_ties():
    votes = calculate(pd.Series([1.1] * 66), load_config())[-1]
    assert [v.passed for v in votes] == [False, False, False, True, True]


@pytest.mark.parametrize("returns,ratio", [
    ([0, .1], 0), ([-.001, .1], 1), ([-.1, -.1], .5), ([-.06, -.02, -.02], .6)
])
def test_concentration(returns, ratio):
    value = concentration(returns)
    assert value == pytest.approx(ratio)
    assert Vote("Downside concentration", value, "<=", .5).passed == (ratio <= .5)


@pytest.mark.parametrize("score", range(6))
@pytest.mark.parametrize("invested", [False, True])
def test_actions(score, invested):
    votes = [Vote(f"vote{i}", i, "<", score) for i in range(5)]
    d = decide(votes, invested, load_config())
    actions = (["SELL"] * 3 + ["HOLD"] * 3 if invested
               else ["STAY OUT"] * 4 + ["BUY"] * 2)
    assert d.action == actions[score]
    assert d.score == score
    assert ("none" if score == 5 else f"vote{score}") in d.reason


def test_future_changes_do_not_change_past():
    config = load_config()
    p = pd.Series(np.linspace(1, 1.2, 90))
    before = calculate(p, config)
    p.iloc[80:] = .8
    after = calculate(p, config)
    assert before[:80] == after[:80]
    assert before[80:] != after[80:]
    for invested in (False, True):
        assert [decide(v, invested, config) for v in before[:80]] == [
            decide(v, invested, config) for v in after[:80]]


def test_prior_median_excludes_today():
    config = load_config()
    config["lookbacks"].update(volatility=2, volatility_history=1)
    vote = calculate(pd.Series([1.] * 50 + [1.2]), config)[-1][3]
    assert vote.value == pytest.approx(.1)
    assert vote.threshold == 0 and not vote.passed


@pytest.mark.skipif(not (ROOT / "processed/development.csv").exists(), reason="Prepare ECB data first")
def test_crosscheck_development():
    p = load_prices().usd_per_eur
    rows = calculate(p, load_config())[65:]
    r = p.pct_change()
    sigma = r.rolling(5).apply(np.std, raw=True)
    cutoff = sigma.shift(1).rolling(60).median()
    losses = (-r).clip(lower=0).rolling(10)
    share = (losses.max() / losses.sum()).fillna(0)
    expected = [p > p.rolling(50).mean(), p > p.shift(10), p < p.rolling(5).mean(),
                sigma <= cutoff, share <= .5]
    assert len(rows) == 770
    for j, series in enumerate(expected):
        assert [row[j].passed for row in rows] == series.iloc[65:].tolist()
