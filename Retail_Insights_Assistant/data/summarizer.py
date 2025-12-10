from typing import Dict, Any
import pandas as pd
from ..schema import schema

def basic_kpi_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Compute simple KPIs used as input for LLM summarization.
    """
    df_valid = df.dropna(subset=[schema.amount_col])

    total_sales = df_valid[schema.amount_col].sum()
    total_orders = df_valid[schema.order_id_col].nunique()
    total_qty = df_valid[schema.qty_col].sum()

    by_region = (
        df_valid.groupby(schema.region_col)[schema.amount_col]
        .sum()
        .reset_index()
        .sort_values(schema.amount_col, ascending=False)
        .head(5)
        .to_dict(orient="records")
    )

    by_category = (
        df_valid.groupby(schema.category_col)[schema.amount_col]
        .sum()
        .reset_index()
        .sort_values(schema.amount_col, ascending=False)
        .head(5)
        .to_dict(orient="records")
    )

    # If multi-year data present, you could add YoY here; for now, simple.
    time_min = df_valid[schema.date_col].min()
    time_max = df_valid[schema.date_col].max()

    return {
        "total_sales": float(total_sales),
        "total_orders": int(total_orders),
        "total_quantity": float(total_qty),
        "top_regions": by_region,
        "top_categories": by_category,
        "date_range": {"start": str(time_min), "end": str(time_max)},
    }
