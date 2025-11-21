# Invoice Automation Tool

A local Python tool for processing invoices from PDF files. The tool can handle both digital and scanned PDFs, extract key invoice fields, and save the data to an Excel file.

## Features

- Select an 'Invoices' folder containing PDF files
- Choose a single PDF to process
- **Automatic processing** - invoice details are extracted automatically when you select a PDF
- Automatic detection of digital vs. scanned PDFs
- Extract key invoice fields:
  - Invoice Number
  - Invoice Date
  - Customer Name
  - Customer Address
  - Item Description
  - Quantity
  - Part/Part Number
  - Amount / Tax / Invoice Value
  - Expected Delivery Date
  - Raised By
- Editable review form with confidence scores
- Save data to Excel file (invoices_log.xlsx)
- Clean temporary files after processing
- All processing is done locally (no cloud)

## Requirements

- Python 3.7+
- pdfplumber (for digital PDFs)
- pytesseract + pdf2image (for scanned PDFs)
- Tesseract OCR engine
- pandas + openpyxl (for Excel export)

## Installation

1. Install Python 3.7+ from [python.org](https://www.python.org/downloads/)

2. Install Tesseract OCR:
   - **Windows**: Download installer from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
   - **macOS**: `brew install tesseract`
   - **Linux**: `sudo apt install tesseract-ocr`

3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python invoice_processor.py
```

1. Click "Browse" to select your Invoices folder
2. **Select a PDF from the dropdown** - **the invoice will be processed automatically**
3. Review and edit extracted data if needed
4. Click "Save to Excel" to export the data

## How It Works

- **Digital PDFs**: Uses `pdfplumber` to extract text directly
- **Scanned PDFs**: Uses `pdf2image` to convert to images, then `pytesseract` for OCR
- Confidence scores are calculated based on extraction method and pattern matching quality
- All data is exported to `invoices_log.xlsx` in the selected folder

## License

MIT License