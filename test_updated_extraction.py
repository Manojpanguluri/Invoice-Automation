#!/usr/bin/env python3
"""
Test script for the updated PO extraction logic
"""

import sys
import os
import re

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))

from flexible_po_processor import extract_purchase_order_data

def test_extraction():
    # Sample PO text based on the user's input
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
Buyer Contact ravi.k@apexmfg.com
Vendor Information
Vendor Name Skyline Industrial Supply
Vendor Address Los Angeles, CA, USA
Vendor Number 123456
VAT / Tax ID GSTIN9988XYZ22
Ship to Address
Ship to Address: Warehouse Location
Richfield, WI 53076
Required Ship Date 2025-02-20
Required Delivery Date 2025-02-28
Subtotal 18.50
Currency USD
Line Items
10 PART123 Description 5 3.70 18.50
"""
    
    print("Testing updated PO extraction logic...")
    print("=" * 50)
    
    # Extract data
    po_data, line_items = extract_purchase_order_data(sample_po_text)
    
    # Print results
    print("Extracted Purchase Order Data:")
    for key, value in po_data.items():
        print(f"  {key}: {value}")
    
    print("\nLine Items:")
    for i, item in enumerate(line_items):
        print(f"  Item {i+1}:")
        for k, v in item.items():
            print(f"    {k}: {v}")

if __name__ == "__main__":
    test_extraction()