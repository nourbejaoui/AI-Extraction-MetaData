import pdfplumber

pdf_path = r"C:\Users\Nour\metadata-extraction-using-langextract-and-slm-llm\Contrat Ingenieur Complet.pdf"

full_text = ""
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"

print("PDF CONTENT PREVIEW:\n", full_text[:500])

import langextract as lx

examples = [
    lx.data.ExampleData(
        text="Société : TechSolutions S.A.R.L Adresse : 123 Rue de l’Innovation, Tunis, Tunisie",
        extractions=[
            lx.data.Extraction(
                extraction_class="Société",
                extraction_text="TechSolutions S.A.R.L"
            ),
            lx.data.Extraction(
                extraction_class="Address",
                extraction_text="123 Rue de l’Innovation, Tunis, Tunisie"
            )
        ]
    ),
    lx.data.ExampleData(
        text="Employé : Alex Nour Adresse : 45 Avenue de la Technologie, Tunis, Tunisie",
        extractions=[
            lx.data.Extraction(
                extraction_class="Employee",
                extraction_text="Alex Nour"
            ),
            lx.data.Extraction(
                extraction_class="Address",
                extraction_text="45 Avenue de la Technologie, Tunis, Tunisie"
            )
        ]
    )
]

prompt = """
Extract the following fields from a contract and return them as JSON with an 'extractions' key:
- Company
- Employee
- Address
- Date

Use exact text from the contract. Example output format:
{
  "extractions": [
    {"extraction_class": "Company", "extraction_text": "TechSolutions S.A.R.L"},
    {"extraction_class": "Employee", "extraction_text": "Alex Nour"},
    {"extraction_class": "Address", "extraction_text": "45 Avenue de la Technologie, Tunis, Tunisie"}
  ]
}
"""


result = lx.extract(
    text_or_documents=full_text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemma:2b"
)

print("EXTRACTION RESULT:\n", result)


