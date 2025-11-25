import pytesseract
from PIL import Image
import re
import os

# Configurer le chemin de Tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def run_ocr(image_path: str, lang: str = 'ron') -> dict:
    img = Image.open(image_path)

    # Extraire le texte complet
    full_text = pytesseract.image_to_string(img, lang=lang)

    # Extraire ligne par ligne comme rec_texts
    rec_texts = [line.strip() for line in full_text.split("\n") if line.strip()]

    return {
        "full_text": full_text,
        "rec_texts": rec_texts
    }

def extract_fields(rec_texts: list) -> dict:
    data = {}

    patterns = {
        "Seria": r"Seria\s*[:\-]?\s*([A-Z0-9-]+)",
        "Nume": r"Nume\s*(?:/|–|-)?\s*([A-ZĂÂÎȘȚ ]+)",
        "Prenume": r"Prenume\s*[:\-]?\s*([A-ZĂÂÎȘȚ-]+)",
        "CNP": r"(?:CNP|CUI)\s*[:\-]?\s*(\d+)",
        "Telefon": r"Telefon\s*[:\-]?\s*([0-9+ ]+)",
        "E-mail": r"(?:E-mail|Email)\s*[:\-]?\s*([\w\.-]+@[\w\.-]+)",
        "Adresa": r"(?:Adresă|Adresa)\s*[:\-]?\s*(.+)"
    }

    for key, pattern in patterns.items():
        for line in rec_texts:
            match = re.search(pattern, line, re.IGNORECASE)
            if match:
                data[key] = match.group(1).strip()
                break
        else:
            data[key] = None

    return data

if __name__ == "__main__":
    image_path = r"C:\Users\Nour\metadata-extraction-using-langextract-and-slm-llm\PAD.png"

    result = run_ocr(image_path, lang='ron')

    print("=== TEXTE OCR BRUT ===")
    print(result["full_text"])

    print("\n=== LIGNES RECONNUES (rec_texts) ===")
    for line in result["rec_texts"]:
        print(line)

    fields = extract_fields(result["rec_texts"])

    print("\n=== CHAMPS EXTRAITS ===")
    for k, v in fields.items():
        print(f"{k}: {v}")
