#!/usr/bin/env python3
"""
Script to check the content of the new Excel file format
"""

import pandas as pd

def main():
    # Read the Excel file
    excel_file = 'sample_invoices/purchase_orders_log.xlsx'
    df = pd.read_excel(excel_file)
    
    print("New Excel file content:")
    print("=" * 50)
    print(df.to_string(index=False))

if __name__ == "__main__":
    main()