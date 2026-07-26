#!/usr/bin/env python3
"""
MDComputers Product Scraper
Scrapes product details for a given search query from mdcomputers.in
"""

import sys
import os
import argparse
import urllib.parse
import json
import re
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://mdcomputers.in/index.php"

def get_headers():
    return {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
                      'AppleWebKit/537.36 (KHTML, like Gecko) '
                      'Chrome/122.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
    }

def scrape_mdcomputers(query: str, max_pages: int = 1):
    """
    Scrapes product details from MDComputers search results.
    """
    session = requests.Session()
    session.headers.update(get_headers())
    
    all_products = []
    encoded_query = urllib.parse.quote(query)
    
    for page in range(1, max_pages + 1):
        url = f"{BASE_URL}?route=product/search&search={encoded_query}&page={page}"
        print(f"[+] Fetching Page {page}: {url}")
        
        try:
            response = session.get(url, timeout=15)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"[!] Error fetching page {page}: {e}")
            break
            
        soup = BeautifulSoup(response.text, 'html.parser')
        items = soup.select('.product-grid-item')
        
        if not items:
            print(f"[-] No products found on page {page}.")
            break
            
        print(f"[+] Found {len(items)} products on page {page}.")
        
        for item in items:
            title_el = item.select_one('.product-entities-title a') or item.select_one('.product-image-link img')
            if not title_el:
                continue
                
            title = title_el.get_text(strip=True) if title_el.name == 'a' else title_el.get('alt', '').strip()
            
            link_el = item.select_one('.product-entities-title a') or item.select_one('a.product-image-link')
            link = link_el.get('href', '').strip() if link_el else ''
            
            img_el = item.select_one('img')
            image_url = img_el.get('src', '').strip() if img_el else ''
            
            discount_el = item.select_one('.product-label')
            discount = discount_el.get_text(strip=True) if discount_el else '0%'
            
            # Extract prices
            price_del = item.select_one('.price .del .amount')
            price_ins = item.select_one('.price .ins .amount')
            price_regular = item.select_one('.price .amount') if not (price_del or price_ins) else None
            
            original_price = price_del.get_text(strip=True) if price_del else (price_regular.get_text(strip=True) if price_regular else '')
            sale_price = price_ins.get_text(strip=True) if price_ins else (price_regular.get_text(strip=True) if price_regular else '')
            
            # Stock status detection
            cart_btn = item.select_one('.product-add-btn button')
            stock_status = "In Stock" if cart_btn and "cart.add" in cart_btn.get('onclick', '') else "Out of Stock / Custom"

            all_products.append({
                'title': title,
                'sale_price': sale_price,
                'original_price': original_price,
                'discount': discount,
                'stock_status': stock_status,
                'product_url': link,
                'image_url': image_url
            })
            
        # Check if next page exists in pagination
        next_page = soup.select_one(f'.pagination a[href*="page={page+1}"]')
        if not next_page and page < max_pages:
            print("[*] Reached last page of search results.")
            break

    return all_products

def save_results(products, search_term, output_dir="."):
    """Save scraped products to CSV and JSON formats."""
    if not products:
        print("[!] No products to save.")
        return
        
    sanitized_query = re.sub(r'\W+', '_', search_term).strip('_').lower()
    json_path = os.path.join(output_dir, f"mdcomputers_{sanitized_query}.json")
    csv_path = os.path.join(output_dir, f"mdcomputers_{sanitized_query}.csv")
    
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print(f"[✓] Saved JSON: {json_path}")
    
    df = pd.DataFrame(products)
    df.to_csv(csv_path, index=False, encoding='utf-8')
    print(f"[✓] Saved CSV:  {csv_path}")

def main():
    parser = argparse.ArgumentParser(description="Scrape product details from MDComputers search results.")
    parser.add_argument("search", nargs="?", default="external harddrive", help="Search query term (default: 'external harddrive')")
    parser.add_argument("--pages", type=int, default=1, help="Number of pages to scrape (default: 1)")
    parser.add_argument("--output", default=".", help="Directory to save output files (default: current dir)")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print(f" MDComputers Web Scraper ")
    print(f" Search Query : '{args.search}'")
    print(f" Max Pages    : {args.pages}")
    print("=" * 60)
    
    products = scrape_mdcomputers(args.search, max_pages=args.pages)
    
    print("\n" + "=" * 60)
    print(f" Scraped {len(products)} total items.")
    print("=" * 60)
    
    save_results(products, args.search, args.output)

if __name__ == "__main__":
    main()
