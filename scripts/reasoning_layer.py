import json
inp = "outputs/entities.json"
out = "outputs/final_output.json"
with open(inp, "r", encoding="utf-8") as f:
    d = json.load(f)

entities = d.get("fields_extracted", {})
doc_type = d.get("document_type","unknown")
decision = "Needs Review"; confidence = 0.5
if doc_type=="invoice" and "total_amount" in entities:
    decision="Valid"; confidence=0.94
if doc_type=="resume":
    # simple keyword ranking
    txt = entities.get("vendor","")  # placeholder
    score = 0
    for k in ["python","machine learning","nlp","projects"]:
        if k in txt.lower(): score+=1
    decision = f"Rank_{score}"; confidence = min(0.5+0.1*score,0.95)

outjson = {
  "document_type": doc_type,
  "fields_extracted": entities,
  "decision": decision,
  "confidence_score": confidence,
  "explainability_map": "outputs/heatmap.png"
}
with open(out, "w", encoding="utf-8") as f:
    json.dump(outjson, f, indent=2, ensure_ascii=False)
print("Saved", out)