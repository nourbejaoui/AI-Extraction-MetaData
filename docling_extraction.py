from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions

def run_docling(pdf_path: str) -> str:
    # Configurer les options PDF
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = True
    pipeline_options.do_table_structure = True

    # Créer le convertisseur avec format_options
    converter = DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )

    # Convertir
    result = converter.convert(pdf_path)

    # Récupérer texte brut
    return result.document.export_to_text()


if __name__ == "__main__":
    pdf_path = r"C:\Users\Nour\metadata-extraction-using-langextract-and-slm-llm\Contrat Ingenieur Complet.pdf"

    text = run_docling(pdf_path)

    print("=== TEXTE DOCLING BRUT ===")
    print(text)
