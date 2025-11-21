#!/usr/bin/env python3
"""
Test script for the unified data extraction with confidence scoring
"""

import sys
import os
import json

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))

from invoice_processor import extract_unified_data_with_confidence, generate_extraction_report

def test_extraction():
    # Sample PO text for testing
    sample_po_text = """
PURCHASER AND SOLD TO:
GENERAC POWER SYSTEMS, INC.
PO BOX 295
WAUKESHA, WI 53189 U S
E-MAIL: BRENT.CHAPMAN@GENERAC.COM

Vendor Number: 7002687
PRIME PROGRESSION ROOP POLYMERS
ROOP POLYMERS
BROOKFIELDS BANGALORE, 999999 INDIA
Phone: 011918040788100

Ship to Address:
RICHFIELD
W210N12800 GATEWAY XING
RICHFIELD WI 53076, USA

PO Date: 11/14/2025
PO Number: 4502043197
PO Revision: 00
PO Revision Date: 11/14/2025

Payment Terms: 0.5% 10 Days, Net 30
Incoterms: ZZZ, SEE ROUTING GUIDE
Ship Via: 

Required Ship Date: 01/07/2026
Required Delivery Date: 03/13/2026

Prices are stated in UNITED STATES DOLLAR

SUBTOTAL: 31.20
"""
    
    print("Testing unified data extraction with confidence scoring...")
    
    # Extract data with confidence
    extracted_data = extract_unified_data_with_confidence(sample_po_text)
    
    # Print results
    print("\nExtracted Data:")
    for field_name, field_data in extracted_data.items():
        if field_name == "_extraction_log":
            continue
        if isinstance(field_data, dict):
            print(f"  {field_name}: {field_data.get('value')} (confidence: {field_data.get('confidence')})")
    
    # Generate report
    report_path = "/tmp/extract_report.json"
    json_path = generate_extraction_report(extracted_data, report_path)
    print(f"\nReport generated: {json_path}")
    
    # Print extraction log
    print("\nExtraction Log:")
    for log_entry in extracted_data.get("_extraction_log", []):
        print(f"  {log_entry}")
    
    # Print fixed fields
    fixed_fields = [
        "PO Date", "PO Revision Date", "Buyer Contact", "Buyer Email", "Buyer Phone",
        "Buyer Address", "Vendor Address", "Vendor Number", "Ship to Address",
        "Required Ship Date", "Required Delivery Date", "Invoice Number",
        "Invoice Date", "Customer Name", "Customer Address", "Items", "Raised By"
    ]
    
    print("\nFixed fields that should be present:")
    for field in fixed_fields:
        if field in extracted_data:
            field_data = extracted_data[field]
            if isinstance(field_data, dict):
                print(f"  ✓ {field}: {field_data.get('value')} (confidence: {field_data.get('confidence')})")
            else:
                print(f"  ✓ {field}: {field_data}")
        else:
            print(f"  ✗ {field}: Not found")

if __name__ == "__main__":
    test_extraction()