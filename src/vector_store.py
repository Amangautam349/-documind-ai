import json
import numpy as np
from pathlib import Path


def save_index(chunks, embeddings, folder="data/processed"):
    """Save document chunks and their embeddings."""

    folder_path = Path(folder)
    folder_path.mkdir(parents=True, exist_ok=True)

    chunks_path = folder_path / "chunks.json"
    embeddings_path = folder_path / "embeddings.npy"

    with open(chunks_path, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False)

    np.save(embeddings_path, embeddings)

    print("Index saved successfully.")


def load_index(folder="data/processed"):
    """Load previously saved document chunks and embeddings."""

    folder_path = Path(folder)

    chunks_path = folder_path / "chunks.json"
    embeddings_path = folder_path / "embeddings.npy"

    with open(chunks_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    embeddings = np.load(embeddings_path)

    return chunks, embeddings