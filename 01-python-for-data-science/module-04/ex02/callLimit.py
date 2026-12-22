from typing import Any


def callLimit(limit: int):
    """Return a decorator that lets a function run at most limit times."""
    count = 0

    def callLimiter(function):
        """Wrap function so its calls are counted and limited."""

        def limit_function(*args: Any, **kwargs: Any):
            """Call function if the limit is not reached, else print
            an error."""
            nonlocal count
            if count < limit:
                count += 1
                return function(*args, **kwargs)
            else:
                print(f"Error: {function} call too many times")
        return limit_function

    return callLimiter
