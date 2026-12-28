"""Prepare ECB daily observations offline and load only the requested history."""

import csv
import hashlib
import io
import json
import math
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from zipfile import ZipFile

import pandas as pd
from dateutil.easter import easter

from .config import DEFAULT_CONFIG, SPLITS, load_config

ROOT = DEFAULT_CONFIG.parent / "data"
BASE = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist."
WINDOWS = ("warmup", *SPLITS)


def digest(content):
    return hashlib.sha256(content).hexdigest()


def publication_days(start, end):
    """Weekdays excluding TARGET closures for the planned 2020–25 sample."""
    closed = set()
    for year in range(start.year, end.year + 1):
        sunday = easter(year)
        closed.update([date(year, 1, 1), sunday - timedelta(days=2),
                       sunday + timedelta(days=1), date(year, 5, 1),
                       date(year, 12, 25), date(year, 12, 26)])
    return [d.date() for d in pd.bdate_range(start, end) if d.date() not in closed]


def normalize(rows, start, end):
    prices = {}
    duplicates = 0
    for raw_day, raw_price in rows:
        day = date.fromisoformat(raw_day)
        if not start <= day <= end:
            continue
        try:
            value = float(raw_price)
        except (TypeError, ValueError):
            raise ValueError(f"Missing or malformed USD quote on {day}") from None
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"Invalid USD quote on {day}")
        if day in prices:
            if prices[day] != value:
                raise ValueError(f"Conflicting quotes on {day}")
            duplicates += 1
        prices[day] = value
    return dict(sorted(prices.items())), duplicates


def history_size(config):
    n = config["lookbacks"]
    return max(n["trend"] - 1, n["momentum"], n["pullback"] - 1,
               n["volatility"] + n["volatility_history"], n["downside"])


def prepare(root=ROOT):
    config = load_config()
    windows = config["windows"]
    start, end = windows["warmup"][0], windows["final"][1]
    meta = {"units": "USD per EUR", "sources": {}, "partitions": {},
            "prior_prices_required": history_size(config)}
    exports = []
    for ext in ("zip", "xml"):
        path = root / "raw" / f"ecb.{ext}"
        content = path.read_bytes()
        if ext == "zip":
            with ZipFile(io.BytesIO(content)) as archive:
                text = archive.read("eurofxref-hist.csv").decode("utf-8-sig")
            rows = ((r["Date"], r["USD"]) for r in csv.DictReader(io.StringIO(text)))
        else:
            tree = ET.fromstring(content)
            rows = ((node.get("time"), next((q.get("rate") for q in node
                     if q.get("currency") == "USD"), None))
                    for node in tree.findall(".//{*}Cube[@time]"))
        prices, duplicates = normalize(rows, start, end)
        exports.append(prices)
        meta["sources"][ext] = {
            "url": BASE + ext, "sha256": digest(content),
            "download_file_mtime_utc": datetime.fromtimestamp(
                path.stat().st_mtime, timezone.utc).isoformat(),
            "duplicates_removed": duplicates,
        }
    prices, reference = exports
    if prices != reference:
        raise ValueError("ECB exports disagree on dates or USD quotes")
    expected = set(publication_days(start, end))
    if expected != prices.keys():
        raise ValueError(f"Review publication dates: {sorted(expected ^ prices.keys())}")
    if prices.get(date(2021, 1, 4)) != 1.2296:
        raise ValueError("Unexpected USD per EUR reference on 2021-01-04")

    output = root / "processed"
    output.mkdir(exist_ok=True)
    for name in WINDOWS:
        first, last = windows[name]
        days = [d for d in prices if first <= d <= last]
        if not days or (name == "warmup" and len(days) < history_size(config)):
            raise ValueError(f"Insufficient history in {name}")
        payload = ("date,usd_per_eur\n" + "".join(
            f"{d},{prices[d]}\n" for d in days)).encode()
        (output / f"{name}.csv").write_bytes(payload)
        meta["partitions"][name] = {
            "first": str(days[0]), "last": str(days[-1]), "rows": len(days),
            "by_year": dict(Counter(d.year for d in days)), "sha256": digest(payload),
        }
    (output / "manifest.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf8")
    return meta


def load_prices(split="development", *, through=None, root=ROOT, config=None):
    """Return a date-indexed frame. Only is_evaluation rows may generate orders."""
    if split not in SPLITS:
        raise ValueError("Unknown evaluation split")
    config = config or load_config()
    windows = config["windows"]
    start, end = windows[split]
    until = date.fromisoformat(str(through)) if through is not None else end
    if not start <= until <= end:
        raise ValueError(f"Requested date outside {split}")
    folder = root / "processed"
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf8"))
    frames = []
    needed = history_size(config)
    for name in WINDOWS[:WINDOWS.index(split) + 1]:
        content = (folder / f"{name}.csv").read_bytes()
        if digest(content) != manifest["partitions"][name]["sha256"]:
            raise ValueError(f"Checksum mismatch in {name}")
        frame = pd.read_csv(io.BytesIO(content), parse_dates=["date"], index_col="date")
        if list(frame.index.date) != publication_days(*windows[name]):
            raise ValueError(f"Dates outside expected calendar in {name}")
        frames.append(frame)
    prior = pd.concat(frames[:-1]).tail(needed)
    current = frames[-1].loc[:str(until)]
    if len(prior) < needed or current.empty:
        raise ValueError("Insufficient history or no published observations")
    return pd.concat([prior.assign(is_evaluation=False), current.assign(is_evaluation=True)])


if __name__ == "__main__":
    for name, details in prepare()["partitions"].items():
        print(name, details["rows"], details["first"], details["last"])
