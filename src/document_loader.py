
import pymupdf


def extract_pages_from_pdf(pdf_path):
    """Extract text from a PDF while preserving page numbers."""

    document = pymupdf.open(pdf_path)

    pages = []

    try:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text()

            if text.strip():
                pages.append({
                    "page_number": page_number,
                    "text": text
                })
    finally:
        document.close()

    return pages
