# Structured Data Extraction Project

This project demonstrates how to extract structured data (e.g., Insurance, Contract, Invoice, Agreements, IDs) from unstructured PDF documents using:

- **LangExtract** (Google’s library for extraction with examples)  
- **Ollama** as a local AI engine  
- **Small Language Models (SLMs)** such as Gemma  
- **Python** (pdfplumber, PyPDF2, json, os) for PDF parsing and saving results  

---

## Prerequisites

1. **Install Python 3.10+**  
   [Download Python](https://www.python.org/downloads/)  

2. **Install Ollama**  
   [Ollama](https://ollama.ai)  

3. **Download the required AI models locally:**

```bash
ollama pull gemma:2b



4. **Create and activate a virtual environment**
python -m venv venv
venv\Scripts\activate

5. **Install Python packages**  
pip install -r requirements.txt


6. **Start Ollama Service in new cmd **  
ollama --version
ollama serve


7. **Run the AI models**  
ollama pull gemma:2b
ollama run gemma:2b

8. **Run Extraction Scripts Standard PDF extraction**  

python extractor.py


9. **Run Extraction with OCR**  
python -m pip install paddleocr paddlepaddle pillow
python extractor_two.py

10. **Run Extraction with OCR**  
python ocr_pad_extraction.py

11. **Run Extraction with docling**
python ocr_pad_extraction.py
python -m pip install docling
python docling_extraction.py

12. **Run Extraction with tesseract**
download and install tesseract https://github.com/UB-Mannheim/tesseract/wiki
python -m pip install pytesseract Pillow
python tesseract_extraction.py


