
from pathlib import Path

from src.document_loader import extract_pages_from_pdf


def load_all_pdfs(folder_path):
    """Discover PDF files and extract their pages."""

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    pdf_files = sorted(folder.glob("*.pdf"))

    documents = []

    for pdf_path in pdf_files:
        try:
            print(f"Reading: {pdf_path.name}")

            pages = extract_pages_from_pdf(pdf_path)

            documents.append({
                "filename": pdf_path.name,
                "pages": pages
            })

            print(f"Successfully read: {pdf_path.name}")

        except Exception as error:
            print(f"Could not read {pdf_path.name}: {error}")

    return documents
