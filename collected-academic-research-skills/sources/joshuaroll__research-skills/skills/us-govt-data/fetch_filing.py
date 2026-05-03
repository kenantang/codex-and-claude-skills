import argparse
import requests
import json
import sys
import re
from html.parser import HTMLParser

class MLStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.reset()
        self.strict = False
        self.convert_charrefs = True
        self.text = []
    def handle_data(self, d):
        self.text.append(d)
    def get_data(self):
        return ''.join(self.text)

def strip_tags(html):
    s = MLStripper()
    s.feed(html)
    return s.get_data()

def get_cik(query, headers):
    # SEC mapping: we get full list and search if not 10 digits
    url = "https://www.sec.gov/files/company_tickers.json"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()
    
    query_upper = query.upper()
    
    # Check if input is already a CIK (digits)
    if query.isdigit() and len(query) == 10:
        return query

    for _, entry in data.items():
        # Match Ticker
        if entry["ticker"] == query_upper:
            return str(entry["cik_str"]).zfill(10)
        # Match Title (Fuzzy-ish: basic substring or exact)
        if query_upper in entry["title"].upper():
             # Prefer exact match if possible, but returning first match for now
             return str(entry["cik_str"]).zfill(10)
             
    return None

def extract_section(text, section="risk"):
    # Very basic heuristic for extraction
    if section == "risk":
        # Look for "Item 1A" pattern
        patterns = [r"Item\s+1A\.?\s+Risk\s+Factors", r"RISK\s+FACTORS"]
    elif section == "mda":
        patterns = [r"Item\s+7\.?\s+Management", r"MANAGEMENT'S\s+DISCUSSION"]
    else:
        return text # No specific section requested

    # Find start
    start_idx = -1
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match:
            start_idx = match.start()
            break
            
    if start_idx == -1:
        return "Section not found."
        
    # Arbitrarily take next 50k chars or try to find next Item
    # This is a hard problem without complex parsing, so we truncate for safety
    return text[start_idx:start_idx+50000] + "\n...[Truncated]..."


def fetch_filings(ticker, form_type="10-K", count=1, clean_text=False, section=None):
    headers = {
        "User-Agent": "AntigravityResearch agent@antigravity.ai",
        "Accept-Encoding": "gzip, deflate",
        "Host": "www.sec.gov"
    }
    
    try:
        cik = get_cik(ticker, headers)
        if not cik:
            print(json.dumps({"error": f"Company/Ticker '{ticker}' not found."}))
            return

        # Submissions API
        url = f"https://data.sec.gov/submissions/CIK{cik}.json"
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        filings = data.get("filings", {}).get("recent", {})
        
        results = []
        found_count = 0
        
        forms = filings.get("form", [])
        dates = filings.get("filingDate", [])
        accessions = filings.get("accessionNumber", [])
        docs = filings.get("primaryDocument", [])
        desc = filings.get("primaryDocDescription", [])
        
        for i in range(len(forms)):
            if found_count >= count:
                break
                
            if forms[i] == form_type:
                acc_no_dashes = accessions[i].replace("-", "")
                doc_url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc_no_dashes}/{docs[i]}"
                
                filing_content = None
                if clean_text or section:
                    # Fetch and process text
                    # Rate limit safety
                    text_resp = requests.get(doc_url, headers=headers)
                    raw_html = text_resp.text
                    clean = strip_tags(raw_html)
                    
                    if section:
                        filing_content = extract_section(clean, section)
                    else:
                        filing_content = clean[:50000] + "..." # Truncate full text
                        
                results.append({
                    "accessionNumber": accessions[i],
                    "filingDate": dates[i],
                    "form": forms[i],
                    "primaryDocumentUrl": doc_url,
                    "description": desc[i] if i < len(desc) else "",
                    "content": filing_content
                })
                found_count += 1
        
        output = {
            "cik": cik,
            "company_name": data.get("name"),
            "query": ticker,
            "filings": results
        }
        
        print(json.dumps(output, indent=2))
        
    except Exception as e:
        error = {"error": str(e)}
        print(json.dumps(error))
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch SEC filings.")
    parser.add_argument("ticker", help="Stock ticker symbol or Company Name")
    parser.add_argument("--type", default="10-K", help="Form type (10-K, 10-Q, 8-K)")
    parser.add_argument("--count", type=int, default=1, help="Number of filings to return")
    parser.add_argument("--clean-text", action="store_true", help="Fetch and strip HTML tags")
    parser.add_argument("--section", choices=["risk", "mda"], help="Extract specific section (implies --clean-text)")
    
    args = parser.parse_args()
    
    fetch_filings(args.ticker, args.type, args.count, args.clean_text, args.section)
