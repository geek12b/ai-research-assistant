import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st

from src.rag import answer_question


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# Custom styling
# --------------------------------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        font-size: 1.05rem;
        color: #666;
        margin-bottom: 2rem;
    }

    .source-card {
        padding: 0.8rem 1rem;
        border-radius: 0.5rem;
        border: 1px solid #ddd;
        margin-bottom: 0.5rem;
    }

    .section-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 0.8rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🔬 Research Assistant")

    st.markdown("---")

    st.markdown("### Knowledge Base")

    st.write("📄 5 scientific papers")
    st.write("🧩 288 text chunks")
    st.write("🧠 Local embeddings")
    st.write("💾 ChromaDB")
    st.write("🤖 Qwen3:8B")

    st.markdown("---")

    st.markdown("### How it works")

    st.write(
        """
        Your question is converted into an embedding,
        relevant passages are retrieved from the
        scientific papers, and a local LLM generates
        an answer using the retrieved context.
        """
    )

    st.markdown("---")

    st.markdown("### Example questions")

    example_questions = [
        "Why can OCT-A visualize microcapillaries better than fundus images?",
        "What are the limitations of AI in ophthalmology?",
        "What challenges are associated with training deep learning models?",
    ]

    for question in example_questions:

        if st.button(
            question,
            use_container_width=True
        ):
            st.session_state.query = question


# --------------------------------------------------
# Main application
# --------------------------------------------------

st.markdown(
    '<div class="main-title">AI Research Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
    Ask questions about the scientific papers in the local knowledge base.
    Answers are generated using retrieved evidence from the papers.
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# Question input
# --------------------------------------------------

if "query" not in st.session_state:
    st.session_state.query = ""


query = st.text_area(
    "Research question",
    value=st.session_state.query,
    height=100,
    placeholder="Ask a question about the research papers..."
)


# --------------------------------------------------
# Ask button
# --------------------------------------------------

col1, col2 = st.columns([1, 5])

with col1:

    ask_button = st.button(
        "🔍 Ask",
        type="primary",
        use_container_width=True
    )


with col2:

    clear_button = st.button(
        "Clear",
        use_container_width=True
    )


if clear_button:

    st.session_state.query = ""

    st.rerun()


# --------------------------------------------------
# Generate answer
# --------------------------------------------------

if ask_button:

    if not query.strip():

        st.warning("Please enter a research question.")

    else:

        with st.spinner(
            "Searching the knowledge base and generating an answer..."
        ):

            answer, sources = answer_question(
                query,
                n_results=5
            )


        # ------------------------------------------
        # Answer
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">Answer</div>',
            unsafe_allow_html=True
        )

        st.markdown(answer)


        # ------------------------------------------
        # Sources
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">Sources</div>',
            unsafe_allow_html=True
        )


        unique_sources = []

        for source in sources:

            source_page = (
                source["source"],
                source["page"]
            )

            if source_page not in unique_sources:

                unique_sources.append(source_page)


        for source, page in unique_sources:

            st.markdown(
                f"""
                <div class="source-card">
                    📄 <strong>{source}</strong>
                    &nbsp; — &nbsp;
                    Page {page}
                </div>
                """,
                unsafe_allow_html=True
            )
