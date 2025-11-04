from PIL import Image, ImageDraw
import easyocr, json, os
reader = easyocr.Reader(['en'], gpu=False)
img_path = "Data/Invoice_2.png"  # update per file or loop
res = reader.readtext(img_path, detail=1)
img = Image.open(img_path).convert("RGBA")
draw = ImageDraw.Draw(img)
keywords = ["total","invoice","amount","vendor","name"]
for bbox, text, conf in res:
    if any(k in text.lower() for k in keywords):
        pts = [tuple(map(int,p)) for p in bbox]
        draw.line(pts + [pts[0]], width=4, fill=(255,0,0,180))
img.save("outputs/heatmap.png")
print("Saved outputs/heatmap.png")