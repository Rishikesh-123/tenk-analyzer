# 10-K Analyzer

A learning project for AI in finance: pull a company's annual report (10-K) from SEC EDGAR and turn it into clean text, ready for an LLM to summarize and flag risks.

## Status
Work in progress. Working now (`edgar.py`):
- Look up a company's SEC ID (CIK) from its ticker
- Find its most recent 10-K filings
- Download a filing and convert it to plain text

Planned next:
- Split the filing into its Items and isolate Item 1A, Risk Factors
- Send Risk Factors to the Claude API for a summary and red flags
- Check every quote the model gives against the filing text
- Compare this year's risks with last year's
- A Streamlit page to use it

## Run it
```bash
git clone https://github.com/Rishikesh-123/tenk-analyzer
cd tenk-analyzer
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export SEC_USER_AGENT="Your Name your.email@example.com"
python3 edgar.py
```
SEC requires a real name and email in the User-Agent of every request.

## Limitations
- The ticker is hardcoded to AAPL while the tool is being built.
- No automated tests yet.

## Built with
Python, requests, BeautifulSoup, SEC EDGAR.
