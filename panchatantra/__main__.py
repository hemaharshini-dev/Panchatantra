import argparse
from pathlib import Path

from .config import DEFAULT_CONFIG, SPLITS, load_config


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check Panchatantra settings only")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--split", choices=SPLITS, default="development")
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    start, end = config["windows"][args.split]
    print(f"EUR/USD | {args.split} | {start} to {end}")
    print("Configuration check only. No data loaded or trades simulated.")
    for section, values in config.items():
        if section != "windows":
            print(f"[{section}]")
            for key, value in values.items():
                print(f"  {key} = {value}")


if __name__ == "__main__":
    main()
