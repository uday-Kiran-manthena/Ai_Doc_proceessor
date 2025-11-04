import easyocr
import cv2
import os

reader = easyocr.Reader(['en'], gpu=False)

# input_path = os.path.join("data", "Sample_invoice.jpg")  
input_path = os.path.join("data", "Invoice_2.png") 
output_path = os.path.join("outputs", "extracted_text.txt")


os.makedirs("outputs", exist_ok=True)

if not os.path.exists(input_path):
    print("Image not Found")
else:
    print("Reading and extracting text from image...")

    results = reader.readtext(input_path)

    with open(output_path, "w", encoding="utf-8") as f:
        for (bbox, text, prob) in results:
            f.write(f"{text}\n")

    print("Text extraction completed!")

