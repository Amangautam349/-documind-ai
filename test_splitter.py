from src.document_scanner import load_all_pdfs
from src.text_splitter import create_document_chunks

print("Starting DocuMind chunking test...")

documents = load_all_pdfs("data/documents")

print(f"\nDocuments loaded: {len(documents)}")

chunks = create_document_chunks(
    documents,
    chunk_size=1000,
    overlap=150
)

print(f"Total chunks created: {len(chunks)}")

if chunks:
    first_chunk = chunks[0]

    print("\n========== FIRST CHUNK ==========")
    print("Filename:", first_chunk["filename"])
    print("Page:", first_chunk["page_number"])
    print("Chunk index:", first_chunk["chunk_index"])
    print("Text length:", len(first_chunk["text"]))
    print("Text preview:", first_chunk["text"][:300])

print("\nChunking test completed.")