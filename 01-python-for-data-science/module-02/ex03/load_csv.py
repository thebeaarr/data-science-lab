import pandas as pd


def load(path : str) -> pd.DataFrame :
    try :
        assert isinstance(path , str) , "path must be string"
        assert path.endswith(".csv")
        df = pd.read_csv(path)
        return df
    except AssertionError as e:
        print(f"AssertiontError: {e}")
        return None
    except OSError as e:
        print(f"{type(e).__name__}: {e}")
        return None
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
        return None