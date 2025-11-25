# ====== imports ======
import os
from paddleocr import PaddleOCR
from PIL import Image
import fitz  # PyMuPDF pour PDF multi-pages
import langextract as lx

# ====== Initialisation OCR ======
ocr = PaddleOCR(lang='fr')  # français, tu peux ajouter 'en'

# ====== Fonctions ======
def ocr_image(image_path):
    """OCR sur une image unique"""
    results = ocr.ocr(image_path, cls=True)
    full_text = ""
    for line in results[0]:
        full_text += line[1][0] + "\n"
    return full_text

def ocr_pdf(pdf_path):
    """OCR sur PDF texte ou scanné multi-pages"""
    full_text = ""
    doc = fitz.open(pdf_path)
    
    for i, page in enumerate(doc):
        # Tenter d'extraire le texte normal
        text = page.get_text()
        if text.strip():
            full_text += text + "\n"
        else:
            # Sinon OCR
            pix = page.get_pixmap(dpi=300)
            img_path = f"temp_page_{i}.png"
            pix.save(img_path)
            full_text += ocr_image(img_path)
            os.remove(img_path)  # nettoyage
    return full_text

# ====== Définir tes exemples Langextract ======
examples = [
    lx.data.ExampleData(
        text="Société : TechSolutions S.A.R.L Adresse : 123 Rue de l’Innovation, Tunis, Tunisie",
        extractions=[
            lx.data.Extraction(extraction_class="Company", extraction_text="TechSolutions S.A.R.L"),
            lx.data.Extraction(extraction_class="Address", extraction_text="123 Rue de l’Innovation, Tunis, Tunisie")
        ]
    ),
    lx.data.ExampleData(
        text="Employé : Alex Nour Date : 01/09/2024",
        extractions=[
            lx.data.Extraction(extraction_class="Employee", extraction_text="Alex Nour"),
            lx.data.Extraction(extraction_class="Date", extraction_text="01/09/2024")
        ]
    )
]

# ====== Définir ton prompt Langextract ======
prompt = """
Extract the following fields and return JSON with 'extractions':
- Company
- Employee
- Address
- Date
"""

# ====== Main ======
def main(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext in [".pdf"]:
        full_text = ocr_pdf(file_path)
    elif ext in [".png", ".jpg", ".jpeg", ".tiff", ".bmp"]:
        full_text = ocr_image(file_path)
    else:
        raise ValueError("Format non supporté : PDF ou image uniquement.")
    
    print("=== OCR TEXT PREVIEW ===")
    print(full_text[:1000])  # aperçu
    
    # ====== Extraction avec Langextract ======
    result = lx.extract(
        text_or_documents=full_text,
        prompt_description=prompt,
        examples=examples,
        model_id="gemma:2b"  # ton SLM via Ollama
    )
    
    print("=== EXTRACTION RESULT ===")
    print(result)

# ====== Exemple d'utilisation ======
if __name__ == "__main__":
    file_path = r"C:\Users\Nour\metadata-extraction-using-langextract-and-slm-llm\Contrat Ingenieur Complet.pdf"  # remplace par ton fichier
    main(file_path)
