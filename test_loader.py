
from src.document_scanner import load_all_pdfs

folder_path = "data/documents"

documents = load_all_pdfs(folder_path)

print("\n========== SCAN SUMMARY ==========")

print(f"Documents processed: {len(documents)}")

for document in documents:
    print(f"\nFilename: {document['filename']}")
    print(f"Extracted characters: {len(document['text'])}")

print("\n========== SCAN COMPLETE ==========")
