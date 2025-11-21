    # Ship to Address - look for shipping address patterns
    data["Ship to Address"] = "Not found"
    ship_section_start = -1
    # Find where ship to section starts
    for i, line in enumerate(lines):
        if re.search(r'(ship\s+to|delivery\s+address)', line, re.IGNORECASE):
            ship_section_start = i
            break
    
    # If we found ship to section, extract address from there
    if ship_section_start >= 0:
        address_lines = []
        for j in range(ship_section_start+1, min(ship_section_start+15, len(lines))):
            # Check if line looks like an address and is not another field
            if not re.search(r'(invoice\s+number|customer\s+name|payment|terms|vendor|subtotal|total|line\s+item)', lines[j], re.IGNORECASE):
                if re.search(r'(street|ave|road|rd|st|drive|dr|lane|ln|blvd|way|court|ct|circle|cir|boulevard|place|pl|square|sq|trail|tr|pkwy|parkway|unit|apt|#|richfield|wi|usa|\d{5})', lines[j], re.IGNORECASE) or \
                   re.search(r'[A-Z][a-z]+\s*,\s*[A-Z]{2}\s*\d{5}', lines[j]) or \
                   re.search(r'\d+\s+[A-Z]', lines[j]):
                    address_lines.append(lines[j].strip())
                    if len(address_lines) >= 2:  # Got enough address lines
                        break
        if address_lines:
            data["Ship to Address"] = ", ".join(address_lines)
    
    # If not found, look for specific shipping addresses
    if data["Ship to Address"] == "Not found":
        richfield_line = -1
        for i, line in enumerate(lines):
            if re.search(r'richfield', line, re.IGNORECASE):
                richfield_line = i
                break
        
        if richfield_line >= 0:
            address_lines = []
            for j in range(richfield_line, min(richfield_line+10, len(lines))):
                # Look for lines with state and zip code patterns
                if re.search(r'(wi|usa|\d{5})', lines[j], re.IGNORECASE) and \
                   not re.search(r'(subtotal|total|line\s+item)', lines[j], re.IGNORECASE):
                    address_lines.append(lines[j].strip())
                    if len(address_lines) >= 2:  # Got enough address lines
                        break
            if address_lines:
                # Join the address lines but exclude any line that contains item data
                clean_address_lines = []
                for addr_line in address_lines:
                    if not re.search(r'(\d+\s+[A-Z0-9]+\s+.*?\d+\s+\d+\.\d{2}\s+\d+\.\d{2})', addr_line):
                        clean_address_lines.append(addr_line)
                if clean_address_lines:
                    data["Ship to Address"] = ", ".join(clean_address_lines)
    
    # If still not found, look for address patterns more broadly
    if data["Ship to Address"] == "Not found":
        # Look for address patterns that include Richfield, WI, or similar
        for i, line in enumerate(lines):
            if re.search(r'(richfield.*wi|\d{5}.*usa)', line, re.IGNORECASE):
                # Collect this line and the previous line if it looks like part of the address
                address_lines = []
                if i > 0 and re.search(r'[A-Z][a-z]+', lines[i-1]):
                    address_lines.append(lines[i-1].strip())
                address_lines.append(line.strip())
                data["Ship to Address"] = ", ".join(address_lines)
                break