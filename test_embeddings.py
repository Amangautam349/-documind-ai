from src.document_scanner import load_all_pdfs
from src.text_splitter import create_document_chunks
from src.embedding_generator import (
    load_embedding_model,
    generate_embeddings
)

# 1. Load documents
documents = load_all_pdfs("data/documents")

# 2. Create chunks
chunks = create_document_chunks(
    documents,
    chunk_size=1000,
    overlap=150
)

print(f"\nTotal chunks: {len(chunks)}")

# 3. Load embedding model
print("\nLoading embedding model...")
model = load_embedding_model()

# 4. Generate embeddings for the first five chunks
sample_chunks = chunks[:5]

embeddings = generate_embeddings(sample_chunks, model)

# 5. Inspect the results
print("\n========== EMBEDDING RESULTS ==========")

print("Number of embeddings:", len(embeddings))
print("Vector dimensions:", embeddings.shape)

print("\nFirst embedding:")
print(embeddings[0])

print("\nEmbedding generation completed.")