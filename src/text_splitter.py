def split_text(text, chunk_size=1000, overlap=150):
    """Split text into overlapping chunks."""

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_document_chunks(documents, chunk_size=1000, overlap=150):
    """Create text chunks while preserving their PDF source information."""

    all_chunks = []

    for document in documents:
        filename = document["filename"]

        for page in document["pages"]:
            page_number = page["page_number"]
            page_text = page["text"]

            page_chunks = split_text(
                page_text,
                chunk_size=chunk_size,
                overlap=overlap
            )

            for chunk_index, chunk_text in enumerate(page_chunks):
                all_chunks.append({
                    "filename": filename,
                    "page_number": page_number,
                    "chunk_index": chunk_index,
                    "text": chunk_text
                })

    return all_chunks