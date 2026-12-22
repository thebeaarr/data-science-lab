def square(x: int | float) -> int | float:
    """Return x multiplied by itself."""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x raised to the power of itself."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a function that applies function to the last result
    each time it is called."""
    count = 0

    def inner() -> float:
        """Apply function to the saved value, save and return it."""
        nonlocal x
        nonlocal count
        count = count + 1
        x = function(x)
        return x
    return inner
