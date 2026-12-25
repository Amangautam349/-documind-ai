from sentence_transformers import SentenceTransformer


def load_embedding_model(model_name="sentence-transformers/all-MiniLM-L6-v2"):
    """Load the sentence embedding model."""

    model = SentenceTransformer(model_name)

    return model


def generate_embeddings(chunks, model, batch_size=32):
    """Convert document chunks into numerical embeddings."""

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings