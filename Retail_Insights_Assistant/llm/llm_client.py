from typing import List, Dict, Any
from ..config import llm_config
from openai import OpenAI

class LLMClient:
    """
    Thin wrapper around OpenAI Chat Completions.
    If you want Gemini, replace the implementation here.
    """
    def __init__(self):
        if llm_config.provider != "openai":
            raise NotImplementedError("Only OpenAI provider implemented in this sample.")
        self.client = OpenAI(api_key=llm_config.api_key)

    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.1) -> str:
        response = self.client.chat.completions.create(
            model=llm_config.model_name,
            messages=messages,
            temperature=temperature,
        )
        return response.choices[0].message.content.strip()
