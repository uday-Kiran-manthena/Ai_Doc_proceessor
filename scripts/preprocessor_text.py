import json
import re
import os

os.makedirs("outputs", exist_ok=True)

with open("outputs/extracted_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

clean_text = re.sub(r"[^a-zA-Z0-9:\n\s,.%-]", "", text)
clean_text = re.sub(r"\s+", " ", clean_text).strip()

if "invoice" in clean_text.lower():
    doc_type = "invoice"
elif "resume" in clean_text.lower():
    doc_type = "resume"
else:
    doc_type = "general_document"

invoice_no = re.search(r"INV[- ]?\d+", clean_text)
invoice_no = invoice_no.group(0) if invoice_no else "N/A"

processed_data = {
    "document_type": doc_type,
    "invoice_number": invoice_no,
    "clean_text": clean_text[:500]
}

output_path = "outputs/processed_text.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(processed_data, f, indent=4, ensure_ascii=False)

print(f"Text preprocessed successfully! Saved to {output_path}")