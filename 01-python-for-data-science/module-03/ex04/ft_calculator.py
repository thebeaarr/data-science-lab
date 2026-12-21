class calculator:
    """Vector operations usable without creating a calculator object."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Print the dot product: the sum of element-wise products."""
        v = [m * n for m, n in zip(V1, V2)]
        print(f"Dot product is: {sum(v)}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Print the element-wise sum of two vectors of the same size."""
        v = [float(m + n) for m, n in zip(V1, V2)]
        print(f"Add Vector is : {v}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Print the element-wise difference V1 - V2 (same size)."""
        v = [float(m - n) for m, n in zip(V1, V2)]
        print(f"Sous Vector is: {v}")
