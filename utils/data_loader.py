from pathlib import Path
from functools import lru_cache

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "orders_sample.csv"


@lru_cache(maxsize=1)
def load_orders_data() -> pd.DataFrame:
    """
    Load demo orders data with light typing and cleaning.

    Expected columns:
    - order_id
    - customer_id
    - order_date
    - amount
    """
    df = pd.read_csv(DATA_PATH)
    if "order_date" in df.columns:
        df["order_date"] = pd.to_datetime(df["order_date"])
    return df

