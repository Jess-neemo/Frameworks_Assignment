import pandas as pd

def load_metadata(filepath, nrows=None):
    df = pd.read_csv(filepath, nrows=nrows, dtype={'journal': 'string', 'title': 'string'}, low_memory=False)
    print(f"✅ Loaded {len(df)} rows")
    return df