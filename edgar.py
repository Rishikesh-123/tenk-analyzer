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

def get_10k_filings(cik, limit=2):
    url = f"https://data.sec.gov/submissions/CIK{cik}.json"
    response = requests.get(url, headers=HEADERS)
    recent = response.json()["filings"]["recent"]
    filings = []
    for form, accession, date, document in zip(
        recent["form"],
        recent["accessionNumber"],
        recent["filingDate"],
        recent["primaryDocument"],
    ):
        if form == "10-K":
            filings.append({"accession": accession, "date": date, "document": document})
        if len(filings) == limit:
            break
    return filings

cik = get_cik("AAPL")
print(get_10k_filings(cik))