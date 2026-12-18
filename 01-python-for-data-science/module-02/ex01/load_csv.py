import pandas as pd


def load(path: str) -> pd.DataFrame:
    """Loads the csv file, check the path, returns the dataset as dataframe"""
    try:
        assert isinstance(path, str), "path must be str"
        assert path.endswith(".csv"), "file must be end with .csv"
        df = pd.read_csv(path)
        assert not df.empty, "df is empty"
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return None
    except OSError as e:
        print(f"{type(e).__name__}: {e}")
        return None
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
        return None
