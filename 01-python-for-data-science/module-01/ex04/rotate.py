from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def cut_square(arr: np.ndarray) -> np.ndarray:
    """Cut a 400x400 square from the image and keep one channel.

    Keeps rows 100 to 499 (Y axis), columns 450 to 849 (X axis)
    and only the first channel (red). The slice 0:1 keeps the
    channel axis, so the result has the shape (400, 400, 1).
    """
    assert isinstance(arr, np.ndarray) and arr.ndim == 3, \
        "image must be a 3D array (rows, cols, channels)"
    assert arr.shape[0] >= 500 and arr.shape[1] >= 850, \
        "image is too small for the square"
    return arr[100:500, 450:850, 0:1]


def transpose_matrix(matrix: list) -> np.ndarray:
    """Transpose a 2D matrix by hand, without any library.

    Swaps rows and columns: the value at (row i, col j) moves
    to (row j, col i), so an m x n matrix becomes n x m.
    """
    m, n = len(matrix), len(matrix[0])
    transposed = [[0] * m for _ in range(n)]

    for i in range(m):
        for j in range(n):
            transposed[j][i] = matrix[i][j]
    return np.array(transposed)


def display(img: np.ndarray) -> None:
    """Display the image in grayscale, with the scale on both axes."""
    plt.imshow(img, cmap="gray")
    plt.show()


def main():
    """Load animal.jpeg, cut a square from it, transpose it by hand,
    print the shapes and the pixels, then display the result.
    """
    try:
        img = ft_load("animal.jpeg")
        assert img.size != 0, "could not load the image"

        square = cut_square(img)
        print(f"The shape of image is: {square.shape}")
        print(square)

        transposed = transpose_matrix(square[:, :, 0].tolist())
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)

        display(transposed)
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
