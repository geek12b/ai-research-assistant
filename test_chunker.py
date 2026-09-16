from src.pdf_loader import extract_text_from_pdf
from src.chunker import chunk_pages


pdf_path = "data/papers/paper1.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = chunk_pages(
    pages,
    source="paper1.pdf"
)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks[:5]):

    print("\n" + "=" * 80)
    print(f"CHUNK {i + 1}")
    print("=" * 80)

    print("SOURCE:", chunk["source"])
    print("PAGE:", chunk["page"])
    print("CHARACTERS:", len(chunk["text"]))

    print("\nTEXT:")
    print(chunk["text"])
