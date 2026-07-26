#!/bin/bash
# ==============================================================================
# S&P 500 Companies CSV Parser
# Given a CSV URL (or default), outputs Company Name, Location, and Founding Year
# sorted numerically by Founding Year.
# ==============================================================================

# Default CSV URL if not provided as argument $1
DEFAULT_URL="https://raw.githubusercontent.com/datasets/s-and-p-500-companies/refs/heads/main/data/constituents.csv"
CSV_URL="${1:-$DEFAULT_URL}"

# Use Python 3 for robust CSV parsing (handles quotes and commas in fields correctly)
python3 -c "
import sys
import csv
import re
import urllib.request

url = sys.argv[1]

try:
    req = urllib.request.Request(
        url, 
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    with urllib.request.urlopen(req) as response:
        content = response.read().decode('utf-8')
except Exception as e:
    sys.exit(f'Error downloading CSV from {url}: {e}')

lines = content.splitlines()
reader = csv.DictReader(lines)
records = []

for row in reader:
    company = row.get('Security', '').strip()
    location = row.get('Headquarters Location', '').strip()
    founded_raw = row.get('Founded', '').strip()
    
    # Extract four-digit year for sorting (earliest year if multiple mentioned)
    years = re.findall(r'\b(1\d{3}|20\d{2})\b', founded_raw)
    sort_year = int(min(years)) if years else 9999
    
    records.append((sort_year, company, location, founded_raw))

# Sort by founding year ascending, then by company name
records.sort(key=lambda x: (x[0], x[1]))

# Header output
header = f'{\"COMPANY NAME\":<42} | {\"LOCATION\":<40} | {\"FOUNDING YEAR\"}'
print(header)
print('-' * len(header))

# Rows output
for sort_year, company, location, founded_raw in records:
    year_display = founded_raw if founded_raw else 'N/A'
    print(f'{company:<42} | {location:<40} | {year_display}')
" "$CSV_URL"
