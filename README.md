# AI Research Assistant — Local Scientific RAG System

A local Retrieval-Augmented Generation (RAG) system for asking questions about scientific literature. The system ingests research papers, converts them into searchable semantic representations, retrieves relevant evidence, and uses a local Qwen3 LLM to generate citation-grounded answers.

The entire pipeline runs locally using Python, ChromaDB, Ollama, and Streamlit.

## Overview

Large language models can generate fluent answers, but they do not automatically have access to a user's private research documents.

This project demonstrates how to build a complete RAG pipeline that connects:

**Scientific PDFs → Text Processing → Embeddings → Vector Search → Retrieved Evidence → Local LLM → Answer + Sources**

The current knowledge base contains:

* 5 scientific papers
* 59 processed pages
* 288 indexed text chunks
* 384-dimensional semantic embeddings
* Local Qwen3:8B generation

## Architecture

```text
                 Scientific Papers
                        │
                        ▼
                ┌─────────────────┐
                │   PDF Loader    │
                │    PyMuPDF      │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │     Chunker     │
                │ Sentence-aware  │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │   Embeddings    │
                │ MiniLM 384-dim  │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │    ChromaDB     │
                │  Vector Store   │
                └────────┬────────┘
                         │
                         │
User Question ───────────┤
                         ▼
                ┌─────────────────┐
                │    Retriever    │
                │ Semantic Search │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │     Qwen3       │
                │   Local LLM     │
                └────────┬────────┘
                         │
                         ▼
                Answer + Citations
                         │
                         ▼
                ┌─────────────────┐
                │    Streamlit    │
                │       UI        │
                └─────────────────┘
```

## Key Features

### 1. Scientific PDF ingestion

Research papers are extracted using PyMuPDF.

The ingestion pipeline:

* extracts text page by page
* preserves page metadata
* detects and removes reference sections
* prepares documents for semantic retrieval

### 2. Sentence-aware chunking

Documents are divided into approximately 1,000-character chunks.

Rather than blindly cutting text at a fixed character count, the chunker attempts to preserve sentence boundaries and uses approximately 100 characters of overlap when long paragraphs must be split.

This helps keep retrieved passages semantically coherent.

### 3. Semantic embeddings

Each document chunk is converted into a numerical vector using:

`all-MiniLM-L6-v2`

The resulting 384-dimensional embeddings allow the system to search for passages based on semantic meaning rather than exact keyword matches.

### 4. Vector retrieval

ChromaDB stores:

* document chunks
* embeddings
* source filenames
* page numbers

At query time, the user's question is embedded and compared with the stored vectors to retrieve the most relevant passages.

### 5. Local LLM generation

Retrieved evidence is provided to:

`Qwen3:8B`

through:

`Ollama`

The model is instructed to answer using only the retrieved sources and to include source/page citations.

No OpenAI API or cloud LLM API is required.

### 6. Streamlit research interface

The application provides a simple browser-based interface for:

* asking research questions
* viewing generated answers
* inspecting source documents
* viewing source page numbers
* trying example research questions

## Technology Stack

| Component             | Technology            |
| --------------------- | --------------------- |
| Language              | Python                |
| Document processing   | PyMuPDF               |
| Embeddings            | Sentence Transformers |
| Embedding model       | all-MiniLM-L6-v2      |
| Vector database       | ChromaDB              |
| LLM                   | Qwen3:8B              |
| Local inference       | Ollama                |
| Web interface         | Streamlit             |
| Deep learning runtime | PyTorch               |

## Project Structure

```text
.
├── app/
│   └── app.py
│
├── data/
│   └── papers/
│       └── paper1.pdf ... paper5.pdf
│
├── src/
│   ├── chunker.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── pdf_loader.py
│   ├── rag.py
│   ├── retriever.py
│   └── vector_store.py
│
├── tests/
├── test_chunker.py
├── test_embeddings.py
├── test_ollama.py
├── test_pdf.py
├── test_rag.py
├── test_retriever.py
├── test_vector_store.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## How the RAG Pipeline Works

### Offline ingestion

When research papers are added to the knowledge base:

1. PDFs are loaded with PyMuPDF.
2. Text is extracted page by page.
3. Reference sections are removed.
4. Text is divided into sentence-aware chunks.
5. Each chunk is converted into a semantic embedding.
6. Chunks, embeddings, and page metadata are stored in ChromaDB.

### Query-time retrieval

When a user asks a question:

1. The question is converted into an embedding.
2. ChromaDB performs semantic similarity search.
3. The top relevant passages are retrieved.
4. Retrieved passages are inserted into the LLM prompt.
5. Qwen3 generates an answer using the supplied evidence.
6. The Streamlit application displays the answer and source information.

## Running Locally

### Requirements

* Python 3.10+
* Ollama
* Qwen3:8B
* Git

### 1. Clone the repository

```text
git clone https://github.com/geek12b/ai-research-assistant.git
cd ai-research-assistant
```

### 2. Create the virtual environment

```text
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```text
pip install -r requirements.txt
```

### 4. Install the local LLM

Make sure Ollama is installed and then pull the model:

```text
ollama pull qwen3:8b
```

### 5. Build the vector database

Run:

```text
python test_vector_store.py
```

This processes the papers in `data/papers/` and creates the local ChromaDB index.

### 6. Start the application

Run:

```text
streamlit run app/app.py
```

The Streamlit interface will open in the browser.

## Example Questions

Example questions include:

* Why can OCT-A visualize microcapillaries better than fundus images?
* What are the limitations of AI in ophthalmology?
* What challenges are associated with training deep learning models?

## Engineering Decisions

### Why RAG?

Instead of asking the LLM to answer directly, the system first retrieves relevant evidence from the research collection.

This reduces dependence on the model's pretrained knowledge and allows answers to be grounded in a specific document collection.

### Why local inference?

Running the LLM locally provides:

* no external API dependency
* no per-query API cost
* greater control over research data
* reproducible experimentation

### Why semantic retrieval?

Keyword search can miss conceptually related passages that use different terminology.

Embedding-based retrieval allows the system to search based on semantic similarity.

### Why sentence-aware chunking?

Arbitrary fixed-size splitting can break important information across chunk boundaries.

Sentence-aware splitting attempts to preserve meaningful textual units while still keeping chunks small enough for retrieval.

## Current Limitations

This is the first working version of the system.

Current limitations include:

* small research-paper collection
* dense-vector retrieval only
* no reranking stage
* citation validation is not yet automated
* retrieval and generation latency have not yet been optimized
* answer quality evaluation is currently limited

These limitations provide clear directions for future engineering improvements.

## Future Improvements

Potential production-oriented improvements include:

* retrieval evaluation and benchmarking
* hybrid keyword + semantic retrieval
* reranking
* stronger embedding models
* automated citation validation
* hallucination and groundedness evaluation
* query caching
* inference optimization
* model quantization
* batching
* API-based serving
* Docker deployment
* observability and latency monitoring

## Project Goal

This project was built as a hands-on exploration of modern AI application engineering, with emphasis on understanding the components of a RAG system rather than hiding the architecture behind a high-level framework.

The implementation intentionally uses individual components for document processing, embeddings, retrieval, LLM inference, and the application layer so that each stage can be measured and improved independently.

