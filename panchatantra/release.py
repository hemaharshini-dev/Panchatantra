"""Verify the locked source and data fingerprints before evaluating the holdout."""

import hashlib
import json

from .config import DEFAULT_CONFIG
from .data import load_prices
from .report import generate


def verify_snapshot(root):
    lock = json.loads((root / "docs/freeze.json").read_text(encoding="utf8"))
    for name, expected in lock["files"].items():
        content = (root / name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f"Frozen file changed: {name}")
    manifest = json.loads((root / "data/processed/manifest.json").read_text(encoding="utf8"))
    if manifest["partitions"] != lock["partitions"]:
        raise ValueError("Processed data does not match the frozen snapshot")


def evaluate(config):
    verify_snapshot(DEFAULT_CONFIG.parent)
    frame = load_prices("final", config=config)
    return generate(frame, config, split="final")
