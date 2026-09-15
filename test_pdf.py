from src.pdf_loader import extract_text_from_pdf


pdf_path = "data/papers/paper1.pdf"

pages = extract_text_from_pdf(pdf_path)

print(f"Number of pages: {len(pages)}")

for page in pages[:2]:
    print("\n" + "=" * 80)
    print(f"PAGE {page['page']}")
    print("=" * 80)
    print(page["text"][:2000])
