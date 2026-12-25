from src.document_scanner import load_all_pdfs
from src.text_splitter import create_document_chunks
from src.embedding_generator import (
    load_embedding_model,
    generate_embeddings
)
from src.vector_store import save_index


# 1. Load documents
documents = load_all_pdfs("data/documents")

# 2. Create all chunks
chunks = create_document_chunks(documents)

print(f"\nTotal chunks: {len(chunks)}")

# 3. Load embedding model
model = load_embedding_model()

# 4. Generate embeddings for all chunks
embeddings = generate_embeddings(
    chunks,
    model,
    batch_size=32
)

print("Embedding shape:", embeddings.shape)

# 5. Save everything
save_index(chunks, embeddings)

print("Index creation completed.")