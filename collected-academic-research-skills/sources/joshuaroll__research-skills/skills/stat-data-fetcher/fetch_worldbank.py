import argparse
import requests
import json
import sys
import csv
import io

# Small embedded map for common country codes to improve usability
# In a full production app, we'd fetch the full list from WB API and cache it.
COMMON_COUNTRIES = {
    "UNITED STATES": "US", "USA": "US", "AMERICA": "US",
    "CHINA": "CN", "PRC": "CN",
    "JAPAN": "JP",
    "GERMANY": "DE",
    "FRANCE": "FR",
    "UK": "GB", "UNITED KINGDOM": "GB", "BRITAIN": "GB",
    "INDIA": "IN",
    "BRAZIL": "BR",
    "RUSSIA": "RU"
}

def resolve_country(country_input):
    # Split by semicolon
    inputs = country_input.split(";")
    resolved = []
    
    for c in inputs:
        c_upper = c.upper().strip()
        if len(c_upper) == 2:
            resolved.append(c_upper)
        elif c_upper in COMMON_COUNTRIES:
            resolved.append(COMMON_COUNTRIES[c_upper])
        else:
            # Pass through and hope API understands or user meant code
            resolved.append(c)
            
    return ";".join(resolved)

def fetch_worldbank(search=None, indicator=None, countries="US", date_range="2020:2024", output_format="json"):
    base_url = "http://api.worldbank.org/v2"
    
    try:
        if search:
            # Search for indicators
            url = f"{base_url}/indicator"
            params = {
                "format": "json",
                "per_page": 10,
                "q": search
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if len(data) < 2:
                print(json.dumps([]))
                return

            results = []
            for item in data[1]:
                results.append({
                    "id": item["id"],
                    "name": item["name"],
                    "unit": item.get("unit", ""), # Upgrade: Unit
                    "sourceNote": item["sourceNote"][:300] + "..." if item.get("sourceNote") else ""
                })
            
            print(json.dumps(results, indent=2))
            return

        if indicator:
            resolved_countries = resolve_country(countries)
            
            url = f"{base_url}/country/{resolved_countries}/indicator/{indicator}"
            params = {
                "format": "json",
                "date": date_range,
                "per_page": 100
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if len(data) < 2 or not data[1]:
                print(json.dumps({"message": "No data found or invalid parameters."}))
                return

            clean_data = []
            for entry in data[1]:
                clean_data.append({
                    "country": entry["country"]["value"],
                    "iso3": entry["countryiso3code"],
                    "year": entry["date"],
                    "value": entry["value"],
                    "indicator": entry["indicator"]["value"],
                    "unit": entry.get("unit", "") # Might be empty in data response
                })
            
            if output_format == "csv":
                # CSV Export logic
                output = io.StringIO()
                writer = csv.DictWriter(output, fieldnames=["country", "iso3", "year", "value", "indicator", "unit"])
                writer.writeheader()
                writer.writerows(clean_data)
                print(output.getvalue())
            else:
                print(json.dumps(clean_data, indent=2))
            
        else:
            print(json.dumps({"error": "Must provide either --search or --indicator"}))

    except Exception as e:
        error = {"error": str(e)}
        print(json.dumps(error))
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch World Bank Data.")
    parser.add_argument("--search", help="Search term for indicators")
    parser.add_argument("--indicator", help="Indicator ID")
    parser.add_argument("--country", default="US", help="Country code or Name (e.g. US;France)")
    parser.add_argument("--date", default="2020:2024", help="Date range")
    parser.add_argument("--format", choices=["json", "csv"], default="json", help="Output format")
    
    args = parser.parse_args()
    
    fetch_worldbank(args.search, args.indicator, args.country, args.date, args.format)
