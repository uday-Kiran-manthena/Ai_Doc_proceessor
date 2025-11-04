import json
import os

input_path = "./outputs/processed_text.json"   # ✅ Correct relative path
output_path = "./outputs/structured_output.json"

# Read preprocessed text
if not os.path.exists(input_path):
    print("⚠️ Processed text file not found. Please run text_preprocessor.py first.")
else:
    with open(input_path, "r", encoding="utf-8") as file:
        text = file.read()

    # Basic keyword-based document type detection
    if "invoice" in text.lower():
        doc_type = "invoice"
    elif "education" in text.lower() or "skills" in text.lower():
        doc_type = "resume"
    else:
        doc_type = "report"

    structured_data = {
        "document_type": doc_type,
        "content": text
    }

    # Save JSON output
    with open(output_path, "w", encoding="utf-8") as out_file:
        json.dump(structured_data, out_file, indent=4, ensure_ascii=False)

    print(f"✅ JSON file created successfully at: {output_path}")