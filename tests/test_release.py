import pytest

from panchatantra import release
from panchatantra.__main__ import main
from panchatantra.config import load_config
from panchatantra.data import load_prices


@pytest.mark.parametrize("args", [[], ["--split", "final", "--config", "docs/rehearsal/unanimous.toml"]])
def test_requires_original_settings_and_explicit_split(args):
    with pytest.raises(SystemExit):
        main(["--final-evaluation", *args])


def test_final_command_on_validation_fixture(tmp_path, monkeypatch):
    # Exercise the complete command using 2024 prices only.
    import panchatantra.__main__ as cli
    config = load_config()
    frame = load_prices("validation")
    config["windows"]["final"] = config["windows"]["validation"]
    monkeypatch.setattr(cli, "load_config", lambda path: config)
    def fixture(split, config):
        assert split == "final"
        return frame
    monkeypatch.setattr(release, "load_prices", fixture)
    monkeypatch.chdir(tmp_path)
    main(["--final-evaluation", "--split", "final"])
    report, = (tmp_path / "reports/final").glob("*/report.md")
    text = report.read_text(encoding="utf8")
    assert "Final report" in text and "2024-01-02" in text and "9,981.16" in text
