#!/usr/bin/env python3
"""
Debug script to test PO extraction
"""

import sys
import os
sys.path.append('/Users/manojpanguluri/invoice automation')

from flexible_po_processor import extract_purchase_order_data

def main():
    # Read the sample PO text
    with open('sample_po.txt', 'r') as f:
        sample_text = f.read()
    
    print("Sample text content:")
    print("=" * 50)
    print(sample_text)
    print("=" * 50)
    
    # Extract data
    po_data, line_items = extract_purchase_order_data(sample_text)
    
    print("\nExtracted Data:")
    print("=" * 50)
    for key, value in po_data.items():
        print(f"{key}: {value}")
    
    print("\nLine Items:")
    print("=" * 50)
    for i, item in enumerate(line_items):
        print(f"Item {i+1}:")
        for k, v in item.items():
            print(f"  {k}: {v}")

if __name__ == "__main__":
    main()