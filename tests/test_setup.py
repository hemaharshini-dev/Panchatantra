import pytest

from panchatantra.__main__ import main
from panchatantra.config import load_config, validate


@pytest.mark.parametrize("args, expected", [
    ([], "development | 2021-01-01 to 2023-12-31"),
    (["--split", "validation"], "validation | 2024-01-01 to 2024-12-31"),
    (["--split", "final"], "final | 2025-01-01 to 2025-12-31"),
])
def test_preview(args, expected, capsys):
    main(args)
    output = capsys.readouterr().out
    assert expected in output
    assert "initial_usd = 10000" in output
    assert "No data loaded" in output


@pytest.mark.parametrize("section, key, value", [
    ("rules", "entry", 0.4),
    ("rules", "exit", 0.9),
    ("account", "spread_bps", -1),
    ("account", "slippage_bps", -1),
    ("account", "initial_usd", 0),
    ("risk", "allocation_cap", 1.01),
    ("risk", "trade_budget", 0),
    ("risk", "stop_loss", float("nan")),
    ("lookbacks", "trend", 0),
    ("lookbacks", "downside", True),
])
def test_invalid_settings(section, key, value):
    settings = load_config()
    settings[section][key] = value
    with pytest.raises(ValueError):
        validate(settings)


def test_shared_boundary():
    settings = load_config()
    windows = settings["windows"]
    windows["final"][0] = windows["validation"][1]
    with pytest.raises(ValueError, match="final must start after"):
        validate(settings)


def test_missing_sections(tmp_path, capsys):
    path = tmp_path / "empty.toml"
    path.write_text("")
    with pytest.raises(SystemExit) as error:
        main(["--config", str(path)])
    assert error.value.code == 2
    assert "[windows]" in capsys.readouterr().err
