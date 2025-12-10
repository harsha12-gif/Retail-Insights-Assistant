import argparse
from ..data.data_loader import load_sales_data
from ..agents.orchestrator import RetailInsightsOrchestrator

def main():
    parser = argparse.ArgumentParser(description="Retail Insights Assistant CLI")
    parser.add_argument("--mode", choices=["summary", "qa"], required=True)
    parser.add_argument("--data-path", type=str, default=None)
    parser.add_argument("--question", type=str, help="Question for QA mode")

    args = parser.parse_args()

    df = load_sales_data(args.data_path)
    orchestrator = RetailInsightsOrchestrator(df)

    if args.mode == "summary":
        summary = orchestrator.summarization_mode()
        print("=== Retail Performance Summary ===")
        print(summary)

    elif args.mode == "qa":
        if not args.question:
            raise ValueError("Question is required in QA mode (--question).")
        res = orchestrator.qa_mode(args.question)
        print("=== Answer ===")
        print(res["answer"])
        print("\n=== Query Spec ===")
        print(res["query_spec"])
        print("\n=== Validation ===")
        print(res["validation"])
        print("\n=== Top Rows ===")
        print(res["raw_results"].head())

if __name__ == "__main__":
    main()
