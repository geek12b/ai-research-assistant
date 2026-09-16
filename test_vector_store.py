from pathlib import Path

from src.pdf_loader import extract_text_from_pdf
from src.chunker import chunk_pages
from src.embeddings import create_embeddings
from src.vector_store import add_chunks, clear_collection


PAPERS_DIR = Path("data/papers")


# Start with a clean knowledge base
clear_collection()


pdf_files = sorted(PAPERS_DIR.glob("*.pdf"))

print(f"Found {len(pdf_files)} PDF files.")


total_chunks = 0


for pdf_path in pdf_files:

    print("\n" + "=" * 80)
    print(f"Processing: {pdf_path.name}")
    print("=" * 80)

    pages = extract_text_from_pdf(pdf_path)

    chunks = chunk_pages(
        pages,
        source=pdf_path.name
    )

    texts = [chunk["text"] for chunk in chunks]

    embeddings = create_embeddings(texts)

    add_chunks(
        chunks,
        embeddings
    )

    total_chunks += len(chunks)

    print(f"Pages: {len(pages)}")
    print(f"Chunks: {len(chunks)}")


print("\n" + "=" * 80)
print("INGESTION COMPLETE")
print("=" * 80)

print(f"PDFs processed: {len(pdf_files)}")
print(f"Total chunks stored: {total_chunks}")
