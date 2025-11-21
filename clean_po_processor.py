#!/usr/bin/env python3
"""
Purchase Order Processing Script - Clean Version

This script processes purchase orders and extracts all required fields into an Excel file
with the exact format you specified.
"""

import os
import sys
import pandas as pd
from datetime import datetime
import tkinter as tk
from tkinter import filedialog
import re

# Try to import pdfplumber
try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    pdfplumber = None
    PDFPLUMBER_AVAILABLE = False


def extract_purchase_order_data(full_text):
    """Extract purchase order specific data with flexible pattern matching"""
    data = {}
    
    # Clean up the text
    full_text = re.sub(r'\n\s*\n', '\n\n', full_text)  # Remove extra blank lines
    full_text = re.sub(r' +', ' ', full_text)  # Remove extra spaces
    
    # Header Information
    # PO Date - look for date patterns near "PO DATE"
    po_date_match = re.search(r"(?:p\s*o\s*date).*?(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})", full_text, re.IGNORECASE)
    data["PO Date"] = po_date_match.group(1).strip() if po_date_match else "Not found"
    
    # PO Number - look for number patterns near "PO NUMBER"
    po_number_match = re.search(r"(?:po\s*number).*?([A-Z0-9\-\/]+)", full_text, re.IGNORECASE)
    data["PO Number"] = po_number_match.group(1).strip() if po_number_match else "Not found"
    
    # PO Revision - look for revision patterns
    po_revision_match = re.search(r"(?:po\s*revision).*?([A-Z0-9]+)", full_text, re.IGNORECASE)
    data["PO Revision"] = po_revision_match.group(1).strip() if po_revision_match else "Not found"
    
    # PO Revision Date - look for date patterns near "PO REVISION DATE"
    po_rev_date_match = re.search(r"(?:po\s*revision\s*date).*?(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})", full_text, re.IGNORECASE)
    data["PO Revision Date"] = po_rev_date_match.group(1).strip() if po_rev_date_match else "Not found"
    
    # Payment Terms
    payment_terms_match = re.search(r"(?:payment\s*terms)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["Payment Terms"] = payment_terms_match.group(1).strip() if payment_terms_match else "Not found"
    
    # Incoterms
    incoterms_match = re.search(r"(?:incoterms)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["Incoterms"] = incoterms_match.group(1).strip() if incoterms_match else "Not found"
    
    # Ship Via
    ship_via_match = re.search(r"(?:ship\s*via)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["Ship Via"] = ship_via_match.group(1).strip() if ship_via_match else "Not found"
    
    # Buyer Information
    # Purchaser - look for company name patterns
    purchaser_match = re.search(r"(?:purchaser\s*and\s*sold\s*to)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["Purchaser"] = purchaser_match.group(1).strip() if purchaser_match else "Not found"
    
    # Buyer Address - extract address lines after purchaser
    buyer_address_match = re.search(r"(?:purchaser\s*and\s*sold\s*to)[:\s]*[^\n]+\s*\n\s*([^\n]+(?:\s*\n\s*[^\n]+)*)", full_text, re.IGNORECASE)
    if buyer_address_match:
        address_lines = buyer_address_match.group(1).strip().split('\n')
        clean_lines = [line.strip() for line in address_lines if line.strip() and not line.startswith('[') and 'name:' not in line.lower()]
        data["Buyer Address"] = ", ".join(clean_lines[:3])
    else:
        data["Buyer Address"] = "Not found"
    
    # Buyer Contact
    buyer_contact_match = re.search(r"(?:buyer\s*name|contact\s*name)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["Buyer Contact"] = buyer_contact_match.group(1).strip() if buyer_contact_match else "Not found"
    
    # Buyer Email
    email_match = re.search(r"(?:e\-mail|email)[:\s]*([^\s\n]+@[^s\n]+)", full_text, re.IGNORECASE)
    data["Buyer Email"] = email_match.group(1).strip() if email_match else "Not found"
    
    # Buyer Phone
    buyer_phone_match = re.search(r"(?:phone)[:\s]*([0-9\-\(\)\s]+)", full_text, re.IGNORECASE)
    data["Buyer Phone"] = buyer_phone_match.group(1).strip() if buyer_phone_match else "Not found"
    
    # Vendor Information
    # Vendor Name - look for vendor company names
    vendor_name_match = re.search(r"(?:vendor\s*number.*\n)([^\n]+)", full_text, re.IGNORECASE)
    if vendor_name_match:
        data["Vendor Name"] = vendor_name_match.group(1).strip()
    else:
        # Try to find vendor name in other patterns
        vendor_patterns = [
            r"(?:prime\s*progression.*?roop\s*polymers)",
            r"(?:roop\s*polymers.*)",
            r"(?:vendor.*\n)([^\n]+)"
        ]
        for pattern in vendor_patterns:
            match = re.search(pattern, full_text, re.IGNORECASE)
            if match:
                data["Vendor Name"] = match.group(1).strip() if match.lastindex else match.group(0).strip()
                break
        else:
            data["Vendor Name"] = "Not found"
    
    # Vendor Address
    vendor_address_match = re.search(r"(?:brookfields.*?india)", full_text, re.IGNORECASE)
    data["Vendor Address"] = vendor_address_match.group(0).strip() if vendor_address_match else "Not found"
    
    # Vendor Number
    vendor_number_match = re.search(r"(?:vendor\s*number)[:\s]*([0-9]+)", full_text, re.IGNORECASE)
    data["Vendor Number"] = vendor_number_match.group(1).strip() if vendor_number_match else "Not found"
    
    # Vendor Phone
    vendor_phone_match = re.search(r"(?:phone)[:\s]*([0-9\-\(\)\s]+)", full_text, re.IGNORECASE)
    data["Vendor Phone"] = vendor_phone_match.group(1).strip() if vendor_phone_match else "Not found"
    
    # VAT / Tax ID
    vat_match = re.search(r"(?:vat\s*reg\.?\s*no|tax\s*id)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["VAT / Tax ID"] = vat_match.group(1).strip() if vat_match else "Not found"
    
    # Shipping Information
    # Ship to Address
    ship_to_match = re.search(r"(?:ship\s*to\s*address)[:\s]*([^\n]+(?:\s*\n\s*[^\n]+){0,3})", full_text, re.IGNORECASE)
    if ship_to_match:
        ship_text = ship_to_match.group(1).strip()
        ship_lines = [line.strip() for line in ship_text.split('\n') if line.strip()]
        data["Ship to Address"] = ", ".join(ship_lines)
    else:
        data["Ship to Address"] = "Not found"
    
    # Required Ship Date
    ship_date_match = re.search(r"(?:required\s*ship\s*date)[:\s]*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})", full_text, re.IGNORECASE)
    data["Required Ship Date"] = ship_date_match.group(1).strip() if ship_date_match else "Not found"
    
    # Required Delivery Date
    delivery_date_match = re.search(r"(?:required\s*delivery\s*date|delivery\s*date)[:\s]*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})", full_text, re.IGNORECASE)
    data["Required Delivery Date"] = delivery_date_match.group(1).strip() if delivery_date_match else "Not found"
    
    # Line Item Information
    line_items = []
    
    # Look for line item patterns - this is more complex and would need refinement for different formats
    # For now, let's look for common patterns
    lines = full_text.split('\n')
    for i, line in enumerate(lines):
        # Look for lines that contain part numbers and quantities
        if re.search(r"[A-Z0-9]{5,}.*\d+.*[\d\.]+", line):
            # Extract item details
            item_data = {
                "Line Item No": "Not found",
                "Part Number": "Not found",
                "Drawing No": "Not found",
                "Material Description": "Not found",
                "UOM (Unit of Measure)": "Not found",
                "Quantity": "Not found",
                "Unit Price": "Not found",
                "Extended Price": "Not found"
            }
            
            # Try to extract specific fields
            part_match = re.search(r"([A-Z0-9]{5,})", line)
            if part_match:
                item_data["Part Number"] = part_match.group(1)
                item_data["Drawing No"] = part_match.group(1)
            
            # Extract quantity and price patterns
            qty_price_match = re.search(r"([A-Z]+)\s+(\d+)\s+([\d\.]+)", line)
            if qty_price_match:
                item_data["UOM (Unit of Measure)"] = qty_price_match.group(1)
                item_data["Quantity"] = qty_price_match.group(2)
                item_data["Unit Price"] = qty_price_match.group(3)
            
            line_items.append(item_data)
            break  # Just get the first match for now
    
    # If no line items found, add a placeholder
    if not line_items:
        line_items.append({
            "Line Item No": "Not found",
            "Part Number": "Not found",
            "Drawing No": "Not found",
            "Material Description": "Not found",
            "UOM (Unit of Measure)": "Not found",
            "Quantity": "Not found",
            "Unit Price": "Not found",
            "Extended Price": "Not found"
        })
    
    # Totals
    # Subtotal
    subtotal_match = re.search(r"(?:subtotal)[:\s]*([0-9\.,]+)", full_text, re.IGNORECASE)
    data["Subtotal"] = subtotal_match.group(1).strip() if subtotal_match else "Not found"
    
    # Currency
    currency_match = re.search(r"(?:prices\s*are\s*stated\s*in)[:\s]*([^\n]+)", full_text, re.IGNORECASE)
    data["Currency"] = currency_match.group(1).strip() if currency_match else "Not found"
    
    return data, line_items
