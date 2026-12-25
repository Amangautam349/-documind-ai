
from src.embedding_generator import load_embedding_model
from src.vector_store import load_index
from src.retriever import search_chunks


# 1. Load the previously saved index
chunks, embeddings = load_index()

print(f"Loaded chunks: {len(chunks)}")
print(f"Loaded embeddings: {embeddings.shape}")


# 2. Load the embedding model
model = load_embedding_model()


# 3. Ask the user for a question
query = input("\nAsk a question about your documents: ")


# 4. Search for relevant chunks
results = search_chunks(
    query,
    chunks,
    embeddings,
    model,
    top_k=3
)


# 5. Display search results
print("\n========== SEARCH RESULTS ==========")

for rank, result in enumerate(results, start=1):

    print(f"\nResult {rank}")
    print("Filename:", result["filename"])
    print("Page:", result["page_number"])
    print("Similarity:", round(result["similarity"], 4))
    print("Text:", result["text"][:500])
