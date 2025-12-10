from typing import Dict, Any, List
import pandas as pd
import json
from ..llm.llm_client import LLMClient
from ..llm.prompts import SUMMARY_SYSTEM, ANSWER_SYSTEM
from ..data.summarizer import basic_kpi_summary
from .language_agent import LanguageToQueryAgent
from .data_agent import DataExtractionAgent
from .validation_agent import ValidationAgent

class RetailInsightsOrchestrator:
    """
    High-level orchestrator for multi-agent workflow.

    Modes:
    - summarization_mode(df)
    - qa_mode(df, question, history)
    """

    def __init__(self, df: pd.DataFrame):
        self.llm = LLMClient()
        self.df = df
        self.lang_agent = LanguageToQueryAgent(self.llm)
        self.data_agent = DataExtractionAgent(df)
        self.validation_agent = ValidationAgent(self.llm)

    # ---------- Summarization Mode ----------
    def summarization_mode(self) -> str:
        metrics = basic_kpi_summary(self.df)
        messages = [
            {"role": "system", "content": SUMMARY_SYSTEM},
            {
                "role": "user",
                "content": json.dumps(metrics),
            },
        ]
        summary = self.llm.chat(messages, temperature=0.3)
        return summary

    # ---------- Q&A Mode ----------
    def qa_mode(self, question: str, history: List[Dict[str, str]] = None) -> Dict[str, Any]:
        history = history or []

        # 1. Language to query spec
        query_spec = self.lang_agent.to_query_spec(question)

        # 2. Data extraction
        df_res = self.data_agent.execute(query_spec)

        # 3. Validation
        validation = self.validation_agent.validate(query_spec, df_res)

        # 4. Answer generation (LLM)
        data_context = {
            "query_spec": query_spec,
            "validation": validation,
            "result_preview": df_res.to_dict(orient="records"),
        }

        messages = [
            {"role": "system", "content": ANSWER_SYSTEM},
            {
                "role": "user",
                "content": (
                    f"User question: {question}\n\n"
                    f"Data context: {json.dumps(data_context)[:6000]} "
                    "(truncated if too long)."
                ),
            },
        ]

        # Add conversation history to keep context
        messages_with_history = history + messages

        answer = self.llm.chat(messages_with_history, temperature=0.2)

        return {
            "answer": answer,
            "query_spec": query_spec,
            "validation": validation,
            "raw_results": df_res,
        }
