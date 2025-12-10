from typing import Dict, Any
import pandas as pd
from ..data.query_engine import QueryEngine

class DataExtractionAgent:
    """
    Executes query specs against the data via QueryEngine.
    """
    def __init__(self, df: pd.DataFrame):
        self.engine = QueryEngine(df)

    def execute(self, query_spec: Dict[str, Any]) -> pd.DataFrame:
        return self.engine.run_query(query_spec)
