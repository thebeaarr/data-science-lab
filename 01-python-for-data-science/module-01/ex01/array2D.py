import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """slice me returns a list of the truncated family list
    based on the end and start"""
    try:
        assert isinstance(family, list) and len(family) > 0, \
            "family must be a non-empty list"
        assert all(isinstance(row, list) for row in family), \
            "each row must be a list"
        assert all(len(row) == len(family[0]) for row in family), \
            "all rows must be the same size"
        for row in family:
            for n in row:
                assert isinstance(n, (int, float)) \
                    and not isinstance(n, bool), \
                    "elements must be int or float"
        for index in (start, end):
            assert isinstance(index, int) and not isinstance(index, bool), \
                "start and end must be int"

        arr = np.array(family)
        new = arr[start:end]
        print(f"My shape is : {arr.shape}")
        print(f"My new shape is : {new.shape}")
        return new.tolist()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []
    except (ValueError, TypeError) as e:
        print(f"{type(e).__name__}: {e}")
        return []
