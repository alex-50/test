"""CLI: python -m temp_converter <value> <from_unit> <to_unit>"""
import argparse
import sys

from .converter import convert

VALID_UNITS = {"C", "F", "K"}


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="temp_converter",
        description="Конвертация температур между C, F, K.",
    )
    parser.add_argument("value", help="Числовое значение температуры")
    parser.add_argument("from_unit", help="Исходная единица (C/F/K)")
    parser.add_argument("to_unit", help="Целевая единица (C/F/K)")
    return parser.parse_args(argv)


def validate(value: str, from_unit: str, to_unit: str) -> float:
    try:
        numeric = float(value)
    except ValueError:
        raise ValueError(f"Значение должно быть числом, получено: {value!r}")

    if from_unit.upper() not in VALID_UNITS:
        raise ValueError(f"Неизвестная единица: {from_unit!r}")
    if to_unit.upper() not in VALID_UNITS:
        raise ValueError(f"Неизвестная единица: {to_unit!r}")

    return numeric


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        value = validate(args.value, args.from_unit, args.to_unit)
        result = convert(value, args.from_unit.upper(), args.to_unit.upper())
    except ValueError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    print(f"{value:g} {args.from_unit.upper()} = {result:.2f} {args.to_unit.upper()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))