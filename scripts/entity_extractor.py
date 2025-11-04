import json, re, os
inp = "outputs/processed_text.json"
out = "outputs/entities.json"
with open(inp, "r", encoding="utf-8") as f:
    data = json.load(f)
text = data.get("clean_text", data.get("content", ""))

entities = {}
m = re.search(r"INV[- ]?\d+", text, re.I)
if m: entities["invoice_no"] = m.group(0)
m = re.search(r"₹\s?[\d,\.]+|\bRs\.?\s?[\d,\.]+", text)
if m: entities["total_amount"] = m.group(0)
m = re.search(r"(?:(?:Vendor|From|Supplier)[:\s]*)([A-Za-z0-9 &.,\-]+)", text, re.I)
if m: entities["vendor"] = m.group(1).strip()
em = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
if em: entities["email"] = em.group(0)
ph = re.search(r'(\+?\d[\d\-\s]{7,}\d)', text)
if ph: entities["phone"] = re.sub(r'[\s\-]', '', ph.group(1))

result = {"document_type": data.get("document_type","unknown"),
          "fields_extracted": entities}
with open(out, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)
print("Saved", out)