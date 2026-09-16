import re


def split_long_text(text, chunk_size=1000, overlap=100):
    """
    Split long text near chunk_size, preferably at sentence boundaries.
    The overlap is approximately 100 characters and also respects
    sentence boundaries.
    """

    chunks = []

    # Split into sentences while keeping punctuation
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())

    current_chunk = []
    current_length = 0

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        sentence_length = len(sentence)

        # Add sentence if it fits
        if current_length + sentence_length + 1 <= chunk_size:
            current_chunk.append(sentence)
            current_length += sentence_length + 1

        else:
            # Save current chunk
            if current_chunk:
                chunks.append(" ".join(current_chunk))

            # Create overlap from the end of the previous chunk
            overlap_sentences = []
            overlap_length = 0

            for previous_sentence in reversed(current_chunk):

                if overlap_length + len(previous_sentence) + 1 > overlap:
                    break

                overlap_sentences.insert(0, previous_sentence)
                overlap_length += len(previous_sentence) + 1

            # Start new chunk with overlap
            current_chunk = overlap_sentences + [sentence]
            current_length = sum(len(s) + 1 for s in current_chunk)

    # Save remaining sentences
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


def chunk_pages(pages, source, chunk_size=1000, overlap=100):
    chunks = []

    for page in pages:

        text = page["text"].strip()
        page_number = page["page"]

        # Split page into paragraphs
        paragraphs = re.split(r"\n\s*\n", text)

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if not paragraph:
                continue

            # Normal paragraph → keep as one chunk
            if len(paragraph) <= chunk_size:

                chunks.append({
                    "text": paragraph,
                    "page": page_number,
                    "source": source
                })

            # Long paragraph → sentence-aware splitting
            else:

                sub_chunks = split_long_text(
                    paragraph,
                    chunk_size=chunk_size,
                    overlap=overlap
                )

                for sub_chunk in sub_chunks:

                    chunks.append({
                        "text": sub_chunk,
                        "page": page_number,
                        "source": source
                    })

    return chunks
