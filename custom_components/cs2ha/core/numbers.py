from __future__ import annotations


def parse_number(value) -> float | int | None:
    if value is None or value == "":
        return None

    if isinstance(value, bool):
        return int(value)

    if isinstance(value, int | float):
        return value

    try:
        number = float(str(value))
    except (TypeError, ValueError):
        return None

    if number.is_integer():
        return int(number)

    return number


def round_number(value: float, digits: int = 2) -> float:
    return round(value, digits)


def byte_to_percent(value) -> float:
    number = parse_number(value) or 0
    number = max(0, min(255, number))
    return round((number / 255) * 100, 1)


def on_off(value: bool) -> str:
    return "ON" if value else "OFF"

