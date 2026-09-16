import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st

from src.rag import answer_question


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide"
)


st.title("🔬 AI Research Assistant")

st.write(
    "Ask questions about the scientific papers in the local knowledge base."
)


query = st.text_input(
    "Ask a research question:",
    placeholder="Why can OCT-A visualize microcapillaries better than fundus images?"
)


if st.button("Ask"):

    if not query.strip():
        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching the papers and generating an answer..."):

            answer, sources = answer_question(
                query,
                n_results=5
            )

        st.subheader("Answer")

        st.write(answer)

        st.subheader("Sources")

        # Remove duplicate source/page combinations
        unique_sources = []

        for source in sources:

            source_page = (
                source["source"],
                source["page"]
            )

            if source_page not in unique_sources:
                unique_sources.append(source_page)

        for source, page in unique_sources:

            st.write(
                f"📄 {source} — Page {page}"
            )
