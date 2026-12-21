from typing import Any


def _mean(data) -> float:
    """Return the arithmetic mean of a list of numbers."""
    return sum(data) / len(data)


def _median(data) -> float:
    """Return the median (middle value) of a list of numbers.

    With an even count, return the average of the two middle values.
    """
    if len(data) == 0:
        print("ERROR")
        return
    if len(data) % 2 == 0:
        median_value = (sorted(data)[len(data) // 2 - 1]
                        + sorted(data)[len(data) // 2]) / 2
    else:
        median_value = sorted(data)[len(data) // 2]
    return median_value


def _quartile(data) -> list:
    """Return the first and third quartiles (25% and 75%) as floats."""
    if len(data) == 0:
        print("ERROR")
        return
    first_quartile = float(sorted(data)[len(data) // 4])
    third_quartile = float(sorted(data)[len(data) * 3 // 4])
    q = [first_quartile, third_quartile]
    return q


def _var(data) -> float:
    """Return the population variance of a list of numbers."""
    if len(data) == 0:
        print("ERROR")
        return
    mean_value = _mean(data)
    variance = sum((x - mean_value) ** 2 for x in data) / len(data)

    return variance


def std(data) -> float:
    """Return the standard deviation (square root of the variance)."""
    if len(data) == 0:
        print("ERROR")
        return
    variance = _var(data)
    std_dev = variance ** 0.5
    return std_dev


def valid(data) -> bool:
    """Return True if data is non-empty and holds only ints or floats."""
    if len(data) == 0:
        return False
    for value in data:
        if not isinstance(value, (int, float)):
            return False

    return True


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print the statistics requested in kwargs for the numbers in args.

    Args:
        *args: any amount of numbers (int or float).
        **kwargs: the values name the statistics to compute: "mean",
            "median", "quartile", "std" or "var". Keys are ignored.

    Prints "name : result" for each known request, "ERROR" for each
    request when the data is empty or invalid, and nothing for
    unknown requests.
    """
    is_valid = valid(args)

    data = sorted(args) if is_valid else []
    function_map = {
        "mean": _mean,
        "median": _median,
        "quartile": _quartile,
        "var": _var,
        "std": std
    }
    for value in kwargs.values():
        if not valid(data) or not isinstance(value, str):
            print("ERROR")
            continue

        if value in function_map:
            result = function_map[value](data)
            print(f"{value} : {result}")
