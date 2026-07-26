# Data Extraction & Automation Scripts

This repository contains two production-ready scripts:
1. **`mdcomputers_scraper.py`**: A Python script to scrape product details from [MDComputers](https://mdcomputers.in) for any search query.
2. **`parse_sp500.sh`**: A shell script that fetches the S&P 500 constituents CSV dataset and outputs Company Name, Headquarters Location, and Founding Year sorted chronologically.

---

## 1. MDComputers Product Scraper (`mdcomputers_scraper.py`)

### Features
- Scrapes product title, sale price, original price, discount percentage, stock status, product URL, and image URL.
- Supports multi-page pagination with `--pages`.
- Exports results automatically to both **CSV** and **JSON** formats.
- Respects custom User-Agent headers to ensure reliable responses.

### Installation & Usage

```bash
# Clone the repository
git clone <REPOSITORY_URL>
cd internscripts

# Create virtual environment and install requirements
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run scraper for a search term (e.g. "external harddrive")
python mdcomputers_scraper.py "external harddrive" --pages 1

# Custom query and multiple pages
python mdcomputers_scraper.py "graphics card" --pages 2
```

### Sample Output JSON (`mdcomputers_external_harddrive.json`)
```json
[
  {
    "title": "EK-Loop Connect - External USB Cable (1M)",
    "sale_price": "₹550",
    "original_price": "₹1,299",
    "discount": "-58%",
    "stock_status": "In Stock",
    "product_url": "https://mdcomputers.in/product/ek-loop-connect-external-usb-cable",
    "image_url": "https://mdcomputers.in/image/catalog/diy_tools_and_accessories/ekwb/3831109818800/usb-calbe-main.jpg"
  },
  {
    "title": "Pioneer 240GB Type-C External SSD",
    "sale_price": "₹4,940",
    "original_price": "₹9,900",
    "discount": "-50%",
    "stock_status": "In Stock",
    "product_url": "https://mdcomputers.in/product/pioneer-240gb-external-ssd-aps-xs02-240",
    "image_url": "https://mdcomputers.in/image/catalog/ssd/pioneer/aps-xs02-240/aps-xs02-240-image-main.jpg"
  }
]
```

---

## 2. S&P 500 Constituents Parser (`parse_sp500.sh`)

### Features
- Downloads S&P 500 company constituents CSV directly from GitHub dataset URL.
- Handles quoted fields with embedded commas (e.g. `"Saint Paul, Minnesota"`).
- Extracts and sorts companies numerically by founding year in ascending order.
- Outputs cleanly aligned tabular output.

### Usage

```bash
# Make executable
chmod +x parse_sp500.sh

# Execute using default S&P 500 CSV URL
./parse_sp500.sh

# Pass custom CSV URL
./parse_sp500.sh "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/refs/heads/main/data/constituents.csv"
```

### Sample Output
```
COMPANY NAME                               | LOCATION                                 | FOUNDING YEAR
-----------------------------------------------------------------------------------------------------
BNY Mellon                                 | New York City, New York                  | 1784
Molson Coors Beverage Company              | Chicago, Illinois                        | 2005 (Molson 1786, Coors 1873)
State Street Corporation                   | Boston, Massachusetts                    | 1792
JPMorgan Chase                             | New York City, New York                  | 2000 (1799 / 1871)
DuPont                                     | Wilmington, Delaware                     | 2017 (1802)
Colgate-Palmolive                          | New York City, New York                  | 1806
...
```
