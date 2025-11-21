from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

def create_sample_invoice():
    # Create the PDF document
    doc = SimpleDocTemplate("sample_invoices/sample_invoice.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Read the sample invoice text
    with open("sample_invoice.txt", "r") as f:
        lines = f.readlines()
    
    # Add each line to the PDF
    for line in lines:
        line = line.strip()
        if line:
            # Use different styles for headers and regular text
            if line.isupper() and len(line.split()) < 5:
                style = styles['Heading2']
            elif 'Invoice No:' in line or 'Date:' in line:
                style = styles['Normal']
            elif 'Total' in line or 'Subtotal' in line or 'Tax' in line:
                style = styles['Normal']
            else:
                style = styles['Normal']
            
            p = Paragraph(line, style)
            story.append(p)
            story.append(Spacer(1, 12))
        else:
            story.append(Spacer(1, 12))
    
    # Build the PDF
    doc.build(story)
    print("Sample invoice PDF created successfully!")

def create_sample_po():
    # Create the PDF document
    doc = SimpleDocTemplate("sample_invoices/sample_po.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Read the sample PO text
    with open("sample_po.txt", "r") as f:
        lines = f.readlines()
    
    # Add each line to the PDF
    for line in lines:
        line = line.strip()
        if line:
            # Use different styles for headers and regular text
            if line.isupper() and 'GENERAC' in line:
                style = styles['Heading1']
            elif 'PURCHASER' in line or 'VENDOR' in line or 'SHIP' in line:
                style = styles['Heading2']
            elif 'PO DATE' in line or 'PO NUMBER' in line:
                style = styles['Normal']
            elif 'PART NUMBER' in line:
                style = styles['Heading2']
            elif 'SUBTOTAL' in line or 'TOTAL' in line:
                style = styles['Normal']
            else:
                style = styles['Normal']
            
            p = Paragraph(line, style)
            story.append(p)
            story.append(Spacer(1, 12))
        else:
            story.append(Spacer(1, 12))
    
    # Build the PDF
    doc.build(story)
    print("Sample purchase order PDF created successfully!")

if __name__ == "__main__":
    create_sample_invoice()
    create_sample_po()