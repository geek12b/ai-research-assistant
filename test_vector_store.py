from src.pdf_loader import extract_text_from_pdf
from src.chunker import chunk_pages
from src.embeddings import create_embeddings
from src.vector_store import add_chunks


pdf_path = "data/papers/paper1.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = chunk_pages(
    pages,
    source="paper1.pdf"
)

texts = [chunk["text"] for chunk in chunks]

embeddings = create_embeddings(texts)

add_chunks(
    chunks,
    embeddings
)

print(f"Stored {len(chunks)} chunks in ChromaDB.")
