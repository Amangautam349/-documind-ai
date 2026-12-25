import numpy as np


def search_chunks(query, chunks, embeddings, model, top_k=3):
    """Find document chunks most relevant to a user's query."""

    # Convert the user's question into an embedding
    query_embedding = model.encode(
        query,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Calculate cosine similarity
    similarities = embeddings @ query_embedding

    # Find the indices of the highest similarity scores
    best_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in best_indices:
        results.append({
            "filename": chunks[index]["filename"],
            "page_number": chunks[index]["page_number"],
            "text": chunks[index]["text"],
            "similarity": float(similarities[index])
        })

    return results