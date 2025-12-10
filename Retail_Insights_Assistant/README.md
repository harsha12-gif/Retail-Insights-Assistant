Retail Insights Assistant

## Overview

This project implements an intelligent **Retail Insights Assistant** that combines:

- **LLM-based natural language understanding**
- **Multi-agent orchestration**
- **Structured querying over retail sales data**
- **Scalable architecture for 100GB+ datasets**

It supports:
1. **Summarization Mode**  
   Generates a concise performance summary from a sales CSV.
2. **Conversational Q&A Mode**  
   Answers ad-hoc analytical questions like:
   > "Which category saw the highest YoY growth in Q3 in the North region?"

## Project Structure
 **LLM-based natural language understanding**
- **Multi-agent orchestration**
- **Structured querying over retail sales data**
- **Scalable architecture for 100GB+ datasets**
## Setup

### 1. Install dependencies

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
2. Configure environment variables
Create a .env file:
OPENAI_API_KEY=your_key_here
LLM_PROVIDER=openai
LLM_MODEL_NAME=gpt-4o-mini
DATA_PATH=Sales Dataset/Amazon Sale Report.csv
3. Run CLI
Summarization Mode:
python -m src.app.cli --mode summary --data-path "Sales Dataset/Amazon Sale Report.csv"
Q&A Mode:
python -m src.app.cli --mode qa \
  --data-path "Sales Dataset/Amazon Sale Report.csv" \
  --question "Which category generated the highest revenue in 2022?"
4. Run Streamlit UI
streamlit run src/app/streamlit_app.py
Open the provided URL in your browser.
________________________________________

Multi-Agent Design

The assistant uses three main agents:
1.	LanguageToQueryAgent
o	Converts natural language into a structured query_spec JSON.
o	Identifies metrics, dimensions, filters, and time grain.

2.	DataExtractionAgent
o	Translates query_spec into SQL.
o	Executes against DuckDB (backed by the sales dataset).
o	Returns an aggregated DataFrame.

3.	ValidationAgent
o	Checks query results for issues (empty sets, suspicious numbers).
o	Uses LLM to assess validity and confidence.
o	Informs the final answer generation.

The RetailInsightsOrchestrator coordinates these agents in both modes.
________________________________________
Scalability to 100GB+
(brief bullet summary; refer to architecture/architecture_notes.md for diagram-level detail)
•	Raw data → Data lake (S3/ADLS/GCS) → Curated Parquet/Delta.
•	Queries via DuckDB/Trino/BigQuery over partitioned tables.
•	Language Agent infers filters that leverage partitions.
•	Optional vector store for RAG over unstructured reports.
•	Prompt caching & result caching to reduce LLM cost.
________________________________________
Assumptions & Limitations
•	Sample implementation uses pandas + DuckDB in-memory, suitable for demo-scale CSVs.
•	For 100GB+:
o	Replace load_sales_data with warehouse/lake queries.
o	Replace local DuckDB with cloud data warehouse or DuckDB over Parquet in object storage.
•	LLM prompts and schemas are simplified for the sample dataset.
•	No authentication/authorization implemented; would be required in production.
________________________________________
Possible Improvements
•	Add LangGraph / CrewAI to declaratively define agent graph.
•	Add feedback loop to learn from user corrections.
•	Add dashboard view (charts) in Streamlit using time series.
•	Add vector DB for full RAG over historical PDF/PowerPoint reports.

---
