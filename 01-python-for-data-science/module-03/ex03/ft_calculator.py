class calculator:
    """A vector that does in-place arithmetic with a scalar."""

    def __init__(self, v: list[float]) -> None:
        """Store the vector to operate on."""
        self.v = v

    def __add__(self, value: float) -> None:
        """Add the scalar to every element, then print the vector."""
        self.v = [m + value for m in self.v]
        print(self.v)

    def __mul__(self, value: float) -> None:
        """Multiply every element by the scalar, then print the vector."""
        self.v = [m * value for m in self.v]
        print(self.v)

    def __sub__(self, value: float) -> None:
        """Subtract the scalar from every element, then print the vector."""
        self.v = [m - value for m in self.v]
        print(self.v)

    def __truediv__(self, value: float) -> None:
        """Divide every element by the scalar, then print the vector.

        Division by zero prints an error and leaves the vector unchanged.
        """
        if value == 0:
            print("Error: division by zero is not allowed")
            return
        self.v = [m / value for m in self.v]
        print(self.v)
