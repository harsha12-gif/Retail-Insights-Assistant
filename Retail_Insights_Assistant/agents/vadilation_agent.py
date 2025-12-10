from typing import Dict, Any
import json
import pandas as pd
from ..llm.llm_client import LLMClient
from ..llm.prompts import VALIDATION_SYSTEM

class ValidationAgent:
    """
    Validates query spec & results using simple rules + LLM QA.
    """
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client

    def validate(self, query_spec: Dict[str, Any], result_df: pd.DataFrame) -> Dict[str, Any]:
        issues = []

        if result_df.empty:
            issues.append("Result set is empty.")

        if len(result_df) == 1 and result_df.iloc[0].sum() == 0:
            issues.append("Result appears to be all zeros.")

        quick_eval = {
            "row_count": len(result_df),
            "columns": list(result_df.columns),
        }

        messages = [
            {"role": "system", "content": VALIDATION_SYSTEM},
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "query_spec": query_spec,
                        "quick_eval": quick_eval,
                        "sample_rows": result_df.head(5).to_dict(orient="records"),
                    }
                ),
            },
        ]

        raw = self.llm.chat(messages)
        try:
            llm_eval = json.loads(raw)
        except json.JSONDecodeError:
            llm_eval = {
                "is_valid": len(issues) == 0,
                "issues": issues,
                "confidence": 0.5,
                "notes": "Fallback validation due to JSON error",
            }

        if issues:
            llm_eval.setdefault("issues", [])
            llm_eval["issues"].extend(issues)

        return llm_eval
