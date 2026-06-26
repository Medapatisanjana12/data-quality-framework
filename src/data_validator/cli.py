import argparse
import sys

from .engine import ValidationEngine


def main():
    parser = argparse.ArgumentParser(
        description="Data Quality Validation Framework"
    )

    subparsers = parser.add_subparsers(dest="command")

    run_parser = subparsers.add_parser(
        "run",
        help="Run data validation"
    )

    run_parser.add_argument(
        "--config",
        required=True,
        help="Path to configuration file"
    )

    run_parser.add_argument(
        "--data",
        required=True,
        help="Path to CSV file"
    )

    run_parser.add_argument(
        "--output",
        required=True,
        help="Path to output report"
    )

    args = parser.parse_args()

    if args.command == "run":

        engine = ValidationEngine(
            config_path=args.config,
            data_path=args.data
        )

        report = engine.run(output_path=args.output)

        print("=" * 50)
        print("Validation Completed")
        print("=" * 50)
        print(f"Dataset : {report['dataset_name']}")
        print(f"Success : {report['overall_success']}")
        print(f"Report  : {args.output}")

        sys.exit(0)

    parser.print_help()


if __name__ == "__main__":
    main()
