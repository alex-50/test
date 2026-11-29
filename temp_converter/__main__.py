"""CLI: python -m temp_converter <value> <from_unit> <to_unit>"""
import argparse
import sys

from .converter import convert


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="temp_converter",
        description="Конвертация температур между C, F, K.",
    )
    parser.add_argument("value", help="Числовое значение температуры")
    parser.add_argument("from_unit", choices=["C", "F", "K"], help="Исходная единица")
    parser.add_argument("to_unit", choices=["C", "F", "K"], help="Целевая единица")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    result = convert(float(args.value), args.from_unit, args.to_unit)
    print(f"{args.value} {args.from_unit} = {result:.2f} {args.to_unit}")


if __name__ == "__main__":
    main(sys.argv[1:])