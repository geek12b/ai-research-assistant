import pymupdf


def extract_text_from_pdf(pdf_path):
    document = pymupdf.open(pdf_path)

    pages = []
    references_found = False

    for page_number, page in enumerate(document):

        if references_found:
            break

        text = page.get_text().strip()

        # Detect the beginning of the references section
        if page_number > 0:
            lines = text.splitlines()

            for i, line in enumerate(lines):

                clean_line = line.strip().lower()

                if clean_line in [
                    "references",
                    "reference",
                    "bibliography"
                ]:
                    text = "\n".join(lines[:i])
                    references_found = True
                    break

        if text.strip():
            pages.append({
                "page": page_number + 1,
                "text": text
            })

    document.close()

    return pages
