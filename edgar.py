import requests

HEADERS = {"User-Agent": "Your Name your.email@example.com"}

def get_cik(ticker):
    url = "https://www.sec.gov/files/company_tickers.json"
    response = requests.get(url, headers=HEADERS)
    data = response.json()
    for row in data.values():
        if row["ticker"] == ticker.upper():
            return str(row["cik_str"]).zfill(10)
    return None

print(get_cik("AAPL"))