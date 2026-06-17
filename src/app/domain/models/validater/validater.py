from typing import Any


def validate_value_type(value: Any, type: type[object] | tuple[type[object], ...]) -> None:
    if not isinstance(value, type):
        raise TypeError(f"value: {value} is invalid type. please set type: {type}")


def validate_optional_value_type(value: Any, type: type[object] | tuple[type[object], ...]) -> None:
    if value is None:
        return
    validate_value_type(value=value, type=type)


def validate_str_value_length(value: str, min: int, max: int) -> None:
    validate_value_type(value=value, type=str)
    if min > len(value) or max < len(value):
        raise ValueError(f"Invalid value length. Please set length. less {min}~{max}")


def validate_int_value_range(value: int, min: int, max: int) -> None:
    validate_value_type(value=value, type=int)
    if isinstance(value, bool):
        raise TypeError(f"value: {value} is invalid type. please set type: int")
    if min > value or max < value:
        raise ValueError(f"Invalid value range. Please set value. range {min}~{max}")
