from paddleocr import PaddleOCR
import re
import os

def run_ocr(image_path: str, lang: str = 'ro') -> str:
    ocr = PaddleOCR(use_textline_orientation=True, lang=lang)
    result = ocr.ocr(image_path)

    extracted_text = []
    for line in result[0]["rec_texts"]:
        extracted_text.append(line)
    return "\n".join(extracted_text)


def extract_fields(text: str) -> dict:
    data = {}
    text = re.sub(r"\s+", " ", text).strip()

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
        matches = re.findall(pattern, text, re.IGNORECASE)
        data[key] = matches[0].strip() if matches else None

    return data


if __name__ == "__main__":
    image_path = r"C:\Users\Nour\metadata-extraction-using-langextract-and-slm-llm\PAD.png"

    import os

    text = run_ocr(image_path, lang='ro')

    print("=== TEXTE OCR BRUT ===")
    print(text)

    fields = extract_fields(text)
    print("\n=== CHAMPS EXTRAITS ===")
    for k, v in fields.items():
        print(f"{k}: {v}")

