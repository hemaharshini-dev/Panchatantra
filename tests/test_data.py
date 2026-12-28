from datetime import date
from shutil import copyfile

import pytest

from panchatantra.data import ROOT, load_prices, normalize, prepare, publication_days


DAY = date(2021, 1, 4)


@pytest.mark.parametrize("value", ["", None, "NaN", "inf", "0", "-1"])
def test_invalid_rate(value):
    with pytest.raises(ValueError, match="quote"):
        normalize([(str(DAY), value)], DAY, DAY)


def test_duplicates():
    row = (str(DAY), "1.2296")
    assert normalize([row, row], DAY, DAY) == ({DAY: 1.2296}, 1)
    with pytest.raises(ValueError, match="Conflicting"):
        normalize([row, (str(DAY), "1.25")], DAY, DAY)


def test_holiday_and_weekend():
    assert publication_days(date(2021, 4, 1), date(2021, 4, 6)) == [
        date(2021, 4, 1), date(2021, 4, 6)]


@pytest.mark.parametrize("split,limit", [("development", "2024-01-01"),
                                         ("validation", "2025-01-01")])
def test_no_lookahead(split, limit):
    with pytest.raises(ValueError, match="outside"):
        load_prices(split, through=limit)


@pytest.mark.skipif(not (ROOT / "raw/ecb.zip").exists(), reason="Download ECB exports first")
def test_rebuild_and_isolation(tmp_path):
    raw = tmp_path / "raw"
    raw.mkdir()
    for name in ("ecb.zip", "ecb.xml"):
        copyfile(ROOT / "raw" / name, raw / name)
    meta = prepare(tmp_path)
    output = tmp_path / "processed"
    for name, count in zip(("warmup", "development", "validation", "final"),
                           (131, 770, 256, 255)):
        assert meta["partitions"][name]["rows"] == count
        filename = name + ".csv"
        assert (output / filename).read_bytes() == (ROOT / "processed" / filename).read_bytes()
    (output / "final.csv").unlink()
    validation = load_prices("validation", root=tmp_path)
    assert validation.index.max().year == 2024
    assert validation.is_evaluation.sum() == 256
    (output / "validation.csv").unlink()
    dev = load_prices(root=tmp_path)
    assert dev.index.max().year == 2023
    assert dev.is_evaluation.sum() == 770
    assert (~dev.is_evaluation).sum() == 65
    early = load_prices(root=tmp_path, through="2021-01-04")
    assert len(early) == 66
    assert early.iloc[-1].usd_per_eur == 1.2296
    (output / "development.csv").write_text("changed")
    with pytest.raises(ValueError, match="Checksum"):
        load_prices(root=tmp_path)
