import pytesseract
from PIL import Image
import re
import os

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def run_ocr(image_path: str, lang: str = 'fra') -> str:
    """OCR avec Tesseract"""
    text = pytesseract.image_to_string(Image.open(image_path), lang=lang)
    return text


def extract_fields(text: str) -> dict:
    data = {}
    text = re.sub(r"\s+", " ", text).strip()

    patterns = {
        "Employeur": r"Société\s+(.+?)\s+demeurant|ayant son siège social à\s+(.+?)\s+représenté",
        "Représentant": r"représenté\(e\)\s+par\s+Mr\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
        "Salarié": r"Madame\s*/\s*Monsieur\s+([A-Z][a-z]+\s+[A-Z][a-z]+)",
        "Fonction": r"fonction\]?\s*(.*?)\s*\.",
        "Tâches": r"tâches\s+précises\]?\s*(.*?)\.",
        "Date début": r"fixée? au\s+\[?.*?\]?\s*([0-9]{2}/[0-9]{2}/[0-9]{4})",
        "Durée": r"durée précise de\s+([0-9]+.*?)(?:jours|semaines|mois|années)",
        "Lieu": r"Le lieu de travail est\s+([A-Za-z ]+)\.",
        "Durée travail": r"durée de travail hebdomadaire est de\s*([0-9]+ heures)",
        "Horaire": r"horaire normal de travail est de\s*([0-9h à]+.*?)heures\.",
        "Salaire": r"Le salaire initial brut est fixé à\s*([0-9.,€ ]+)",
        "Signature": r"Tunis,\s*Le\s*([0-9/]+)"
    }

    for key, pattern in patterns.items():
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            if isinstance(matches[0], tuple):
                val = " ".join([m for m in matches[0] if m])
                data[key] = val.strip()
            else:
                data[key] = matches[0].strip()
        else:
            data[key] = None

    return data


if __name__ == "__main__":
    # OCR sur toutes les pages du dossier "cdd"
    folder_path = r"C:\Users\Nour\metadata-extraction-using-langextract-and-slm-llm\cdd"
    all_text = ""

    for img in sorted(os.listdir(folder_path)):
        if img.endswith(".png"):
            image_path = os.path.join(folder_path, img)
            print(f"--- OCR {img} ---")
            text = run_ocr(image_path, lang='fra')  
            all_text += "\n" + text  

    print("=== TEXTE OCR COMPLET ===")
    print(all_text)

    fields = extract_fields(all_text)
    print("\n=== CHAMPS EXTRAITS ===")
    for k, v in fields.items():
        print(f"{k}: {v}")
