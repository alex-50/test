"""Базовая конвертация температур между Celsius, Fahrenheit и Kelvin."""


def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def celsius_to_kelvin(c: float) -> float:
    return c + 273.15


def kelvin_to_celsius(k: float) -> float:
    return k - 273.15


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Конвертирует значение между единицами C, F, K."""
    if from_unit == to_unit:
        return value
    if from_unit == "C":
        c = value
    elif from_unit == "F":
        c = fahrenheit_to_celsius(value)
    elif from_unit == "K":
        c = kelvin_to_celsius(value)
    else:
        raise ValueError(f"Неизвестная единица: {from_unit}")

    if to_unit == "C":
        return c
    if to_unit == "F":
        return celsius_to_fahrenheit(c)
    if to_unit == "K":
        return celsius_to_kelvin(c)
    raise ValueError(f"Неизвестная единица: {to_unit}")