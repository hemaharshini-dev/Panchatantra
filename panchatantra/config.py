"""Validate the experiment settings before any data is read."""

import math
import tomllib
from datetime import date
from pathlib import Path

DEFAULT_CONFIG = Path(__file__).resolve().parents[1] / "config.toml"
SPLITS = ("development", "validation", "final")
FIELDS = {
    "windows": ("warmup", *SPLITS),
    "lookbacks": ("trend", "momentum", "pullback", "volatility",
                  "volatility_history", "downside"),
    "rules": ("entry", "exit", "max_downside_concentration"),
    "account": ("initial_usd", "spread_bps", "slippage_bps", "stress_multiplier"),
    "risk": ("allocation_cap", "trade_budget", "stop_loss", "drawdown_halt",
             "monthly_target"),
}


def load_config(path=DEFAULT_CONFIG):
    with Path(path).open("rb") as source:
        settings = tomllib.load(source)
    validate(settings)
    return settings


def validate(settings):
    for section, fields in FIELDS.items():
        values = settings.get(section)
        if not isinstance(values, dict) or set(values) != set(fields):
            raise ValueError(f"[{section}] must contain exactly {', '.join(fields)}")
    if set(settings) != set(FIELDS):
        raise ValueError(f"Unknown sections: {set(settings) - set(FIELDS)}")

    previous_end = None
    for name in FIELDS["windows"]:
        pair = settings["windows"][name]
        if (not isinstance(pair, list) or len(pair) != 2
                or any(type(d) is not date for d in pair) or pair[0] > pair[1]):
            raise ValueError(f"windows.{name} needs [start, end] in date order")
        if previous_end and pair[0] <= previous_end:
            raise ValueError(f"windows.{name} must start after {previous_end}")
        previous_end = pair[1]

    for key, value in settings["lookbacks"].items():
        if type(value) is not int or value < 1:
            raise ValueError(f"lookbacks.{key} must be a positive integer")

    for section in ("rules", "risk", "account"):
        for key, value in settings[section].items():
            if type(value) not in (float, int) or not math.isfinite(value):
                raise ValueError(f"{section}.{key} must be a finite number")
            if section == "risk" and not 0 < value <= 1:
                raise ValueError(f"risk.{key} must be above 0 and at most 1")

    rules = settings["rules"]
    if not 0 <= rules["exit"] < rules["entry"] <= 1:
        raise ValueError("rules must satisfy 0 <= exit < entry <= 1")
    if not 0 <= rules["max_downside_concentration"] <= 1:
        raise ValueError("max_downside_concentration must be between 0 and 1")

    account = settings["account"]
    if account["initial_usd"] <= 0:
        raise ValueError("initial_usd must be positive")
    if account["stress_multiplier"] < 1:
        raise ValueError("stress_multiplier must be at least 1")
    costs = (account["spread_bps"], account["slippage_bps"])
    if min(costs) < 0 or sum(costs) * account["stress_multiplier"] >= 10000:
        raise ValueError("Costs must be nonnegative and below 10000 bps under stress")
