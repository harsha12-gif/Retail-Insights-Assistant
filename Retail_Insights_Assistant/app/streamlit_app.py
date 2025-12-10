#This is your demo UI for screenshots.
import streamlit as st
from ..data.data_loader import load_sales_data
from ..agents.orchestrator import RetailInsightsOrchestrator

@st.cache_resource
def get_orchestrator(data_path: str):
    df = load_sales_data(data_path)
    return RetailInsightsOrchestrator(df)

def main():
    st.title("🧠 Retail Insights Assistant (GenAI + Scalable Data System)")

    data_path = st.text_input("Sales CSV path", "Sales Dataset/Amazon Sale Report.csv")
    orchestrator = get_orchestrator(data_path)

    mode = st.radio("Mode", ["Summarization", "Conversational Q&A"])

    if mode == "Summarization":
        if st.button("Generate Summary"):
            with st.spinner("Analyzing sales data..."):
                summary = orchestrator.summarization_mode()
            st.subheader("Performance Summary")
            st.write(summary)

    else:
        st.write("Ask any retail analytics question in natural language.")
        question = st.text_area("Question", "Which category generated the highest sales in 2022?")
        if st.button("Ask"):
            with st.spinner("Thinking..."):
                res = orchestrator.qa_mode(question)
            st.subheader("Answer")
            st.write(res["answer"])

            with st.expander("Query Spec"):
                st.json(res["query_spec"])

            with st.expander("Validation"):
                st.json(res["validation"])

            with st.expander("Sample Results"):
                st.dataframe(res["raw_results"].head(20))

if __name__ == "__main__":
    main()
