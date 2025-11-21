#!/usr/bin/env python3
"""
Fully Automatic Invoice Processing Script

This script demonstrates the completely automatic processing of invoices:
1. Automatically processes PDF invoices
2. Extracts all required fields
3. Saves data directly to Excel with no manual input
"""

import os
import sys
import pandas as pd
from datetime import datetime
import tkinter as tk
from tkinter import filedialog

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(__file__))

# Import our invoice processor
from invoice_processor import InvoiceProcessor

def process_invoice_automatically(pdf_path, output_folder=None):
    """
    Process a single invoice PDF automatically and save to Excel
    
    Args:
        pdf_path (str): Path to the PDF invoice file
        output_folder (str): Folder to save the Excel file (defaults to PDF folder)
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        print(f"Processing invoice: {pdf_path}")
        
        # Use the folder containing the PDF as output folder if not specified
        if output_folder is None:
            output_folder = os.path.dirname(pdf_path)
        
        # Create a hidden Tk root for the processor
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Create processor instance
        processor = InvoiceProcessor(root)
        
        # Determine if PDF is scanned
        is_scanned = processor.is_scanned_pdf(pdf_path)
        print(f"PDF type: {'Scanned' if is_scanned else 'Digital'}")
        
        # Extract data automatically
        if is_scanned:
            extracted_data = processor.extract_from_scanned_pdf(pdf_path)
        else:
            extracted_data = processor.extract_from_digital_pdf(pdf_path)
        
        # Prepare data for export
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
            "ProcessedBy": "FullyAutomaticInvoiceProcessor",
            "ProcessedAt": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Save to Excel file
        excel_file = os.path.join(output_folder, "invoices_log.xlsx")
        
        # Check if file exists
        if os.path.exists(excel_file):
            # Append to existing file
            existing_df = pd.read_excel(excel_file)
            new_df = pd.DataFrame([export_data])
            combined_df = pd.concat([existing_df, new_df], ignore_index=True)
            combined_df.to_excel(excel_file, index=False)
            print(f"Data appended to existing Excel file: {excel_file}")
        else:
            # Create new file
            df = pd.DataFrame([export_data])
            df.to_excel(excel_file, index=False)
            print(f"Data saved to new Excel file: {excel_file}")
        
        print("Automatic processing completed successfully!")
        return True
        
    except Exception as e:
        print(f"Error processing invoice: {str(e)}")
        return False

def process_folder_automatically(folder_path):
    """
    Process all PDF files in a folder automatically
    
    Args:
        folder_path (str): Path to folder containing PDF invoices
    """
    print(f"Processing all PDFs in folder: {folder_path}")
    
    # Find all PDF files in the folder
    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print("No PDF files found in the folder.")
        return
    
    print(f"Found {len(pdf_files)} PDF files to process.")
    
    # Process each PDF file
    success_count = 0
    for pdf_file in pdf_files:
        pdf_path = os.path.join(folder_path, pdf_file)
        if process_invoice_automatically(pdf_path, folder_path):
            success_count += 1
    
    print(f"Processing complete: {success_count}/{len(pdf_files)} files processed successfully.")

def main():
    """Main function - can be run with command line arguments or interactively"""
    
    # Check if PDF path was provided as command line argument
    if len(sys.argv) > 1:
        pdf_path = sys.argv[1]
        if os.path.exists(pdf_path):
            if os.path.isfile(pdf_path) and pdf_path.lower().endswith('.pdf'):
                # Process single PDF file
                process_invoice_automatically(pdf_path)
            elif os.path.isdir(pdf_path):
                # Process entire folder
                process_folder_automatically(pdf_path)
            else:
                print("Invalid file path provided.")
        else:
            print("File or folder not found.")
        return
    
    # Interactive mode
    print("Fully Automatic Invoice Processing System")
    print("========================================")
    print("1. Process a single PDF file")
    print("2. Process all PDFs in a folder")
    print("3. Exit")
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == "1":
        # Select a single PDF file
        root = tk.Tk()
        root.withdraw()
        pdf_path = filedialog.askopenfilename(
            title="Select Invoice PDF",
            filetypes=[("PDF files", "*.pdf")]
        )
        root.destroy()
        
        if pdf_path and os.path.exists(pdf_path):
            process_invoice_automatically(pdf_path)
        else:
            print("No file selected.")
            
    elif choice == "2":
        # Select a folder
        root = tk.Tk()
        root.withdraw()
        folder_path = filedialog.askdirectory(title="Select Folder with Invoice PDFs")
        root.destroy()
        
        if folder_path and os.path.exists(folder_path):
            process_folder_automatically(folder_path)
        else:
            print("No folder selected.")
            
    elif choice == "3":
        print("Goodbye!")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()