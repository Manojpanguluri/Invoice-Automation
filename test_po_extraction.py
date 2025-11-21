#!/usr/bin/env python3
"""Test script for the updated PO extraction logic"""

import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))

from flexible_po_processor import extract_purchase_order_data

def test_extraction():
    # Sample PO text based on the user's example
    sample_po_text = """
Purchase Order Information
PO Date 2025-02-15
PO Number PO-555789
PO Revision 1
PO Revision Date 2025-02-17
Payment Terms Information
Payment Terms Net 45
Incoterms CIF
Ship Via FedEx Priority
Buyer/Purchaser Information
Purchaser Apex Manufacturing Ltd
Buyer Name Apex Manufacturing Ltd
Buyer Contact Ravi Kumar
Buyer Email ravi.k@apexmfg.com
Buyer Phone +1-555-123-4567
Vendor Information
Vendor Name Skyline Industrial Supply
Vendor Address 123 Industrial Way, Los Angeles, CA 90001, USA
Vendor Number 123456
Vendor Phone +1-555-987-6543
VAT / Tax ID GSTIN9988XYZ22
Ship to Address Richfield, WI 53076, USA
Required Ship Date 2025-02-20
Required Delivery Date 2025-02-28
Line Items
10 PART123 Description 5 3.70 18.50
Subtotal 18.50
Currency USD
"""
    
    print("Testing PO extraction with sample data...")
    print("Sample PO text:")
    print(sample_po_text)
    print("\n" + "="*50 + "\n")
    
    # Extract data
    data, line_items = extract_purchase_order_data(sample_po_text)
    
    # Print results
    print("Extracted Purchase Order Data:")
    for key, value in data.items():
        print(f"  {key}: {value}")
    
    print("\nLine Items:")
    for i, item in enumerate(line_items):
        print(f"  Item {i+1}: {item}")
    
    # Check if key fields are properly extracted
    print("\n" + "="*50)
    print("VERIFICATION RESULTS:")
    
    expected_results = {
        "PO Date": "15-02-2025",
        "PO Number": "PO-555789",
        "PO Revision": "01",
        "PO Revision Date": "17-02-2025",
        "Payment Terms": "Net 45",
        "Incoterms": "CIF",
        "Ship Via": "FedEx Priority",
        "Purchaser": "Apex Manufacturing Ltd",
        "Buyer Name": "Apex Manufacturing Ltd",
        "Buyer Contact": "ravi.k@apexmfg.com",
        "Buyer Email": "ravi.k@apexmfg.com",
        "Buyer Phone": "+1-555-123-4567",
        "Vendor Name": "Skyline Industrial Supply",
        "Vendor Number": "123456",
        "Vendor Phone": "+1-555-987-6543",
        "VAT / Tax ID": "GSTIN9988XYZ22",
        "Ship to Address": "Richfield, WI 53076, USA",
        "Required Ship Date": "20-02-2025",
        "Required Delivery Date": "28-02-2025",
        "Subtotal": "18.50",
        "Currency": "USD"
    }
    
    all_good = True
    for field, expected in expected_results.items():
        actual = data.get(field, "Not found")
        status = "✅ PASS" if actual == expected else "❌ FAIL"
        if actual != expected:
            all_good = False
        print(f"{status} {field}: Expected '{expected}', Got '{actual}'")
    
    print("\n" + "="*50)
    if all_good:
        print("🎉 ALL TESTS PASSED! The extraction logic is working correctly.")
    else:
        print("⚠️  Some tests failed. Please review the extraction logic.")
    
    return data, line_items

if __name__ == "__main__":
    test_extraction()