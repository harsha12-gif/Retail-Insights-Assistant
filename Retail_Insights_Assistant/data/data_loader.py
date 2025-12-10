import pandas as pd
from typing import Optional
from ..config import data_config
from ..schema import schema

def load_sales_data(path: Optional[str] = None) -> pd.DataFrame:
    """
    Load CSV into a pandas DataFrame.
    For 100GB+, this would be replaced by DuckDB or Spark reading from Parquet.
    """
    path = path or data_config.data_path
    df = pd.read_csv(path)

    # Basic cleaning
    if schema.date_col in df.columns:
        df[schema.date_col] = pd.to_datetime(df[schema.date_col], errors="coerce")
    if schema.amount_col in df.columns:
        df[schema.amount_col] = pd.to_numeric(df[schema.amount_col], errors="coerce")
    if schema.qty_col in df.columns:
        df[schema.qty_col] = pd.to_numeric(df[schema.qty_col], errors="coerce")

    return df
