from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """opens an image file (at least jpg or jpeg),
    turns it into RGB pixels, prints the shape of the image:
    (rows, cols, channels) and returns the pixels as np array.
    """
    try:
        assert isinstance(path, str), "path must be string."

        with Image.open(path) as img:
            assert img.format == "JPEG", \
                "format must be JPEG."
            img = img.convert("RGB")
            arr = np.array(img)

        print(f"The shape of image is: {arr.shape}")
        return arr
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return np.array([])
    except OSError as e:
        print(f"{type(e).__name__}: {e}")
        return np.array([])
