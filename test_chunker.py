from src.pdf_loader import extract_text_from_pdf
from src.chunker import chunk_pages


pdf_path = "data/papers/paper1.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = chunk_pages(
    pages,
    source="paper1.pdf"
)

print(f"Number of pages: {len(pages)}")
print(f"Number of chunks: {len(chunks)}")

for i, chunk in enumerate(chunks[:5]):
    print("\n" + "=" * 80)
    print(f"CHUNK {i}")
    print(f"SOURCE: {chunk['source']}")
    print(f"PAGE: {chunk['page']}")
    print("=" * 80)
    print(chunk["text"][:500])
