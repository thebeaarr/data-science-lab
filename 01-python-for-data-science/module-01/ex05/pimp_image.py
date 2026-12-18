import numpy as np
import matplotlib.pyplot as plt


def is_rgb_image(array) -> bool:
    """Check that array is an RGB image: a numpy array of shape
    (rows, cols, 3). Prints a clear error message if it is not.
    """
    if not isinstance(array, np.ndarray) \
            or array.ndim != 3 or array.shape[2] != 3:
        print("Error: the image must be an RGB array (rows, cols, 3)")
        return False
    return True


def display(array: np.ndarray) -> None:
    """Display the image in a window, with the scale on both axes."""
    plt.imshow(array)
    plt.show()


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received.

    Each channel value v becomes 255 - v (allowed: =, +, -, *).
    255 is broadcast to every pixel, and the result always stays
    between 0 and 255, so it can not overflow.
    """
    if not is_rgb_image(array):
        return array
    copy_arr = 255 - array
    display(copy_arr)
    return copy_arr


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keeps only the red channel of the image received.

    Each pixel [R, G, B] is multiplied by the mask [1, 0, 0]
    (allowed: =, *), so it becomes [R, 0, 0].
    """
    if not is_rgb_image(array):
        return array
    copy_arr = array * np.array([1, 0, 0], dtype=np.uint8)
    display(copy_arr)
    return copy_arr


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keeps only the green channel of the image received.

    The red and blue channels are subtracted from themselves
    (allowed: =, -), so each pixel becomes [0, G, 0].
    """
    if not is_rgb_image(array):
        return array
    copy_arr = array.copy()
    copy_arr[:, :, 0] = copy_arr[:, :, 0] - copy_arr[:, :, 0]
    copy_arr[:, :, 2] = copy_arr[:, :, 2] - copy_arr[:, :, 2]
    display(copy_arr)
    return copy_arr


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keeps only the blue channel of the image received.

    The red and green channels are set to 0 by assignment
    (allowed: =), so each pixel becomes [0, 0, B].
    """
    if not is_rgb_image(array):
        return array
    copy_arr = array.copy()
    copy_arr[:, :, 0] = 0
    copy_arr[:, :, 1] = 0
    display(copy_arr)
    return copy_arr


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Turns the image received into shades of grey.

    A pixel is grey when R = G = B. The average (R + G + B) / 3
    needs +, which is not allowed (allowed: =, /), so the green
    channel is assigned to the red and blue channels: each pixel
    becomes [G, G, G]. Green is used because the human eye is the
    most sensitive to it. The shape stays (rows, cols, 3).
    """
    if not is_rgb_image(array):
        return array
    copy_arr = array.copy()
    copy_arr[:, :, 0] = array[:, :, 1] / 1
    copy_arr[:, :, 2] = array[:, :, 1] / 1
    display(copy_arr)
    return copy_arr
