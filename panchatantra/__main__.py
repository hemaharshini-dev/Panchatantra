import argparse
from pathlib import Path

from .config import DEFAULT_CONFIG, SPLITS, load_config


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check Panchatantra settings only")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--split", choices=SPLITS, default="development")
    parser.add_argument("--check-data", action="store_true", help="Verify local price history")
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    start, end = config["windows"][args.split]
    print(f"EUR/USD | {args.split} | {start} to {end}")
    if args.check_data:
        from .data import load_prices
        try:
            prices = load_prices(args.split, config=config)
        except (OSError, ValueError) as error:
            parser.error(f"{error}. Check settings and run python -m panchatantra.data")
        active = prices.is_evaluation
        print(f"{active.sum()} evaluation rows, {(~active).sum()} prior rows. No trades simulated.")
        return
    print("Configuration check only. No data loaded or trades simulated.")
    for section, values in config.items():
        if section != "windows":
            print(f"[{section}]")
            for key, value in values.items():
                print(f"  {key} = {value}")


if __name__ == "__main__":
    main()
