import pandas as pd


def load(path :  str) -> pd.DataFrame:
    try :
        assert isinstance(path , str) , "path must be string"
        assert path.endswith(".csv")
        df = pd.read_csv(path)
        assert not df.empty , "df is empty"
        print(f"Loading dataset of dimensions {df.shape}")
        return df 
    except AssertionError  as e : 
        print(f"AssertionError: {e}")
        return None
    except OSError as e :
        print(f"OSError: {e}")
        return None
    except Exception as e :
        print(f"{type(e)._name__}: {e}")
        return None