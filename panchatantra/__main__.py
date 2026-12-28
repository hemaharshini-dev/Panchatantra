import argparse
from pathlib import Path

from .config import DEFAULT_CONFIG, SPLITS, load_config


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check settings, data or virtual wallet")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--split", choices=SPLITS, default="development")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check-data", action="store_true", help="Verify local price history")
    mode.add_argument("--wallet-demo", action="store_true", help="Run synthetic trades")
    mode.add_argument("--backtest", action="store_true", help="Replay development and save the ledger")
    mode.add_argument("--report", action="store_true", help="Compare development or validation strategies")
    mode.add_argument("--final-evaluation", action="store_true", help="Run the frozen 2025 comparison with --split final")
    mode.add_argument("--explain", metavar="YYYY-MM-DD", help="Explain five votes on a published date")
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
        if args.wallet_demo:
            from .portfolio import demo
            demo(config)
            return
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if args.final_evaluation:
        if args.split != "final" or args.config != DEFAULT_CONFIG:
            parser.error("Use --final-evaluation --split final with the original configuration")
        from .release import evaluate
        try:
            print(evaluate(config))
        except (OSError, ValueError) as error:
            parser.error(str(error))
        return
    start, end = config["windows"][args.split]
    print(f"EUR/USD | {args.split} | {start} to {end}")
    if args.backtest and args.split != "development":
        parser.error("Use --report --split validation for 2024")
    if args.report and args.split == "final":
        parser.error("The final window is reserved for frozen evaluation")
    if args.check_data or args.explain or args.backtest or args.report:
        from .data import load_prices
        try:
            if args.explain and args.split == "final":
                parser.error("The final window is reserved for frozen evaluation")
            prices = load_prices(args.split, config=config)
            if args.report:
                from .report import generate
                print(generate(prices, config, split=args.split))
                return
            if args.backtest:
                from .backtest import development_demo
                development_demo(prices, config)
                return
            if args.explain:
                from .strategy import preview
                preview(prices, config, args.explain)
                return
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
