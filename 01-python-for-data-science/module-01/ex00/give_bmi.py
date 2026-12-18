import numpy as np


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """calculate the bmi of each person, returns a list"""
    try:
        assert isinstance(height, list) and isinstance(weight, list), \
            "params must be lists"
        assert len(height) == len(weight), \
            "height and weight must be the same size"
        for n in height:
            assert isinstance(n, (int, float)) and not isinstance(n, bool), \
                "element must be int or float"
            assert n > 0, "height element must not be 0 or negative"
        for n in weight:
            assert isinstance(n, (int, float)) and not isinstance(n, bool), \
                "element must be int or float"
            assert n >= 0, "weight must be positive or 0"
        h = np.array(height)
        w = np.array(weight)
        return (w / h ** 2).tolist()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """returns boolean list for bmi list checked with the limit"""
    try:
        assert isinstance(bmi, list), "bmi must be list"
        assert type(limit) is int, "limit must be int"
        for n in bmi:
            assert isinstance(n, (int, float)) and not isinstance(n, bool), \
                "bmi must be float or int"
        nb = np.array(bmi)
        return (nb > limit).tolist()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []
