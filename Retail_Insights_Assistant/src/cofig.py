import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class LLMConfig:
    provider: str = os.getenv("LLM_PROVIDER", "openai")  # or "gemini"
    model_name: str = os.getenv("LLM_MODEL_NAME", "gpt-4o-mini")
    api_key: str = os.getenv("OPENAI_API_KEY", "")

@dataclass
class DataConfig:
    data_path: str = os.getenv("DATA_PATH", "Sales Dataset/Amazon Sale Report.csv")
    use_duckdb: bool = True  # for scalability

@dataclass
class AppConfig:
    summarization_max_rows: int = 100_000
    query_max_rows: int = 500_000

llm_config = LLMConfig()
data_config = DataConfig()
app_config = AppConfig()
