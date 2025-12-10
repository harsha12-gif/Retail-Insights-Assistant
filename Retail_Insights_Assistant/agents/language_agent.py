import json
from typing import Dict, Any
from ..llm.llm_client import LLMClient
from ..llm.prompts import LANG_TO_QUERY_SYSTEM
from ..schema import schema

class LanguageToQueryAgent:
    """
    Converts natural language business questions into structured query spec.
    """
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client

    def to_query_spec(self, question: str) -> Dict[str, Any]:
        user_context = {
            "available_columns": list(schema.semantic_mapping.values()),
            "semantic_mapping": schema.semantic_mapping,
        }
        messages = [
            {"role": "system", "content": LANG_TO_QUERY_SYSTEM},
            {
                "role": "user",
                "content": (
                    f"User question: {question}\n\n"
                    f"Schema info: {json.dumps(user_context)}\n\n"
                    "Remember: respond with JSON only."
                ),
            },
        ]
        raw = self.llm.chat(messages)
        try:
            spec = json.loads(raw)
        except json.JSONDecodeError:
            # Fallback minimal spec
            spec = {
                "mode": "aggregation",
                "metrics": ["total_sales"],
                "dimensions": [],
                "filters": [],
                "time_grain": None,
                "limit": 100,
                "notes": "Fallback spec due to JSON error",
            }
        return spec
