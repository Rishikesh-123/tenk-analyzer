import os

import requests
from bs4 import BeautifulSoup

# SEC requires your name and email. Set SEC_USER_AGENT in your terminal; never hard-code it.
HEADERS = {"User-Agent": os.getenv("SEC_USER_AGENT", "Your Name your.email@example.com")}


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


def download_filing_text(cik, filing):
    acc = filing["accession"].replace("-", "")
    url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc}/{filing['document']}"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup.find_all("ix:header"):
        tag.decompose()
    text = soup.get_text("\n")
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


cik = get_cik("AAPL")
filings = get_10k_filings(cik)
text = download_filing_text(cik, filings[0])
print(len(text))
print(text[:500])