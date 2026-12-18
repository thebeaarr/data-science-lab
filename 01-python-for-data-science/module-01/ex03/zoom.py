from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def slice_me(arr: np.ndarray) -> np.ndarray:
    """Zoom on the image by slicing a 400x400 square from it.

    Keeps rows 100 to 499 (Y axis), columns 450 to 849 (X axis)
    and only the first channel (red), using a slice (0:1) so the
    channel axis is kept: the result has the shape (400, 400, 1).
    Prints the new shape and returns the zoomed array.
    """
    assert isinstance(arr, np.ndarray) and arr.ndim == 3, \
        "image must be a 3D array (rows, cols, channels)"
    assert arr.shape[0] >= 500 and arr.shape[1] >= 850, \
        "image is too small for the zoom area"

    zoom = arr[100:500, 450:850, 0:1]
    print(f"New shape after slicing: {zoom.shape}")
    return zoom


def display(sliced: np.ndarray) -> None:
    """Display the zoomed image in grayscale.

    The scale (pixel numbers) is shown on the X and Y axes.
    """
    plt.imshow(sliced, cmap="gray")
    plt.show()


def main():
    """Load animal.jpeg, print its pixels, zoom on it,
    print the zoomed pixels and display the result.
    """
    try:
        ret = ft_load("animal.jpeg")
        assert ret.size != 0, "could not load the image"
        print(ret)

        sliced = slice_me(ret)
        print(sliced)
        display(sliced)
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
