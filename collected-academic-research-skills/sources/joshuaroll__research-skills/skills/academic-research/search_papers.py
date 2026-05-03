import argparse
import requests
import json
import sys
import datetime

def get_citation_velocity(citation_count, year):
    if not year or not citation_count:
        return 0
    current_year = datetime.datetime.now().year
    years_since = max(1, current_year - year)
    return round(citation_count / years_since, 2)

def generate_bibtex(paper):
    # Simple heuristic BibTeX generation
    first_author_last = paper.get("authors", [{}])[0].get("name", "Unknown").split()[-1]
    year = paper.get("year", "Unknown")
    title_word = paper.get("title", "Title").split()[0]
    cite_key = f"{first_author_last}{year}{title_word}"
    
    bib = f"@article{{{cite_key},\n"
    bib += f"  title={{{paper.get('title')}}},\n"
    authors = " and ".join([a["name"] for a in paper.get("authors", [])])
    bib += f"  author={{{authors}}},\n"
    bib += f"  year={{{year}}},\n"
    if paper.get("url"):
        bib += f"  url={{{paper.get('url')}}},\n"
    bib += "}"
    return bib

def search_papers(query, limit=5, year=None, sort="relevance", open_access=False, output_format="json"):
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    
    params = {
        "query": query,
        "limit": limit,
        # added tldr, venue
        "fields": "title,authors,year,abstract,citationCount,url,isOpenAccess,openAccessPdf,tldr,venue"
    }
    
    if year:
        params["year"] = year
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if "data" not in data:
            print(json.dumps([]))
            return

        papers = data["data"]
        
        # Client-side filtering/sorting
        if open_access:
            papers = [p for p in papers if p.get("isOpenAccess")]
            
        if sort == "citationCount":
            papers.sort(key=lambda x: x.get("citationCount") or 0, reverse=True)
        elif sort == "velocity":
             papers.sort(key=lambda x: get_citation_velocity(x.get("citationCount"), x.get("year")), reverse=True)

        formatted_results = []
        bibtex_entries = []

        for p in papers:
            authors = [a["name"] for a in p.get("authors", [])]
            pdf_url = p.get("openAccessPdf", {}).get("url") if p.get("openAccessPdf") else None
            tldr = p.get("tldr", {}).get("text") if p.get("tldr") else None
            velocity = get_citation_velocity(p.get("citationCount"), p.get("year"))
            
            result = {
                "title": p.get("title"),
                "authors": authors,
                "year": p.get("year"),
                "abstract": p.get("abstract"),
                "tldr": tldr,
                "citationCount": p.get("citationCount"),
                "citationsPerYear": velocity,
                "url": p.get("url"),
                "pdf_url": pdf_url,
                "venue": p.get("venue")
            }
            formatted_results.append(result)
            bibtex_entries.append(generate_bibtex(p))
            
        if output_format == "bibtex":
            print("\n\n".join(bibtex_entries))
        else:
            print(json.dumps(formatted_results, indent=2))
        
    except Exception as e:
        error = {"error": str(e)}
        print(json.dumps(error))
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Search academic papers via Semantic Scholar.")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--limit", type=int, default=5, help="Max results")
    parser.add_argument("--year", help="Year range e.g. '2023-2025'")
    parser.add_argument("--sort", choices=["relevance", "citationCount", "velocity"], default="relevance", help="Sort order")
    parser.add_argument("--open-access", action="store_true", help="Filter for open access")
    parser.add_argument("--format", choices=["json", "bibtex"], default="json", help="Output format")
    
    args = parser.parse_args()
    
    search_papers(args.query, args.limit, args.year, args.sort, args.open_access, args.format)
