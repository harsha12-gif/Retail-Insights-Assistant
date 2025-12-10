#This is where DataAgent will call into.
from typing import Dict, Any
import duckdb
import pandas as pd
from ..config import data_config
from ..schema import schema

class QueryEngine:
    """
    Wraps DuckDB over pandas data.
    For 100GB+, this can be swapped with DuckDB over Parquet, BigQuery, etc.
    """
    def __init__(self, df: pd.DataFrame):
        self.df = df
        # Register DataFrame as DuckDB table
        self.con = duckdb.connect(database=":memory:")
        self.con.register("sales", self.df)

    def build_sql_from_spec(self, spec: Dict[str, Any]) -> str:
        metrics_map = {
            "total_sales": f"SUM({schema.amount_col}) as total_sales",
            "total_quantity": f"SUM({schema.qty_col}) as total_quantity",
            "order_count": f"COUNT(DISTINCT {schema.order_id_col}) as order_count",
        }

        select_parts = []
        for dim in spec.get("dimensions", []):
            select_parts.append(dim)
        for metric in spec.get("metrics", []):
            if metric in metrics_map:
                select_parts.append(metrics_map[metric])

        if not select_parts:
            select_clause = f"SELECT SUM({schema.amount_col}) as total_sales"
        else:
            select_clause = "SELECT " + ", ".join(select_parts)

        from_clause = "FROM sales"

        where_clauses = []
        for flt in spec.get("filters", []):
            col = flt["column"]
            op = flt["operator"].lower()
            val = flt["value"]
            if op == "=":
                where_clauses.append(f"{col} = '{val}'")
            elif op == "between" and isinstance(val, list) and len(val) == 2:
                where_clauses.append(f"{col} BETWEEN '{val[0]}' AND '{val[1]}'")
            elif op == "in" and isinstance(val, list):
                in_vals = ", ".join(f"'{v}'" for v in val)
                where_clauses.append(f"{col} IN ({in_vals})")

        where_clause = ""
        if where_clauses:
            where_clause = " WHERE " + " AND ".join(where_clauses)

        group_by_dims = spec.get("dimensions", [])
        group_by_clause = ""
        if group_by_dims:
            group_by_clause = " GROUP BY " + ", ".join(group_by_dims)

        limit_clause = ""
        limit = spec.get("limit")
        if limit:
            limit_clause = f" LIMIT {int(limit)}"

        sql = f"{select_clause} {from_clause}{where_clause}{group_by_clause}{limit_clause};"
        return sql

    def run_query(self, spec: Dict[str, Any]) -> pd.DataFrame:
        sql = self.build_sql_from_spec(spec)
        df_result = self.con.execute(sql).fetchdf()
        return df_result
