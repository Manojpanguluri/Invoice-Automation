import os
import sys
import pandas as pd
from datetime import datetime

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from invoice_processor import InvoiceProcessor
import tkinter as tk

def test_extraction():
    # Create a minimal Tk root for testing
    root = tk.Tk()
    root.withdraw()  # Hide the window
    
    # Create processor instance
    processor = InvoiceProcessor(root)
    
    # Test with our sample PDF
    pdf_path = "sample_invoices/sample_invoice.pdf"
    
    if os.path.exists(pdf_path):
        print(f"Processing {pdf_path}")
        
        # Determine if PDF is scanned
        is_scanned = processor.is_scanned_pdf(pdf_path)
        print(f"PDF is scanned: {is_scanned}")
        
        # Extract data
        if is_scanned:
            extracted_data = processor.extract_from_scanned_pdf(pdf_path)
        else:
            extracted_data = processor.extract_from_digital_pdf(pdf_path)
        
        print("Extracted data:")
        for key, value in extracted_data.items():
            if key == "Items":
                print(f"  {key}:")
                for item in value:
                    print(f"    {item}")
            else:
                print(f"  {key}: {value}")
        
        # Test saving to Excel
        test_save_to_excel(extracted_data)
    else:
        print(f"PDF file not found: {pdf_path}")

def test_save_to_excel(extracted_data):
    try:
        # Flatten items for Excel
        items_list = extracted_data.get("Items", [])
        if items_list:
            items_str = "; ".join([f"{item.get('Item Description', '').strip()} (Qty: {item.get('Quantity', '')}, Amount: {item.get('Amount', '')})" 
                                  for item in items_list])
        else:
            items_str = "No items found"
        
        # Prepare export data
        export_data = {
            "Invoice Number": extracted_data.get("Invoice Number", "Not found"),
            "Invoice Date": extracted_data.get("Invoice Date", "Not found"),
            "Customer Name": extracted_data.get("Customer Name", "Not found"),
            "Customer Address": extracted_data.get("Customer Address", "Not found"),
            "Items": items_str,
            "Expected Delivery Date": extracted_data.get("Expected Delivery Date", "Not applicable"),
            "Raised By": extracted_data.get("Raised By", "Not found"),
            "ProcessedBy": "InvoiceProcessor",
            "ProcessedAt": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Save to Excel
        excel_file = "test_invoices_log.xlsx"
        df = pd.DataFrame([export_data])
        df.to_excel(excel_file, index=False)
        print(f"Data saved to {excel_file}")
        
    except Exception as e:
        print(f"Error saving to Excel: {str(e)}")

if __name__ == "__main__":
    test_extraction()