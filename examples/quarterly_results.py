"""Last five quarters and the shareholding pattern for one company.

    pip install dalalos
    export DALALOS_API_KEY=your_key      # free: https://dalalos.in/dashboard/keys
    python3 examples/quarterly_results.py TCS
"""
import sys

from dalalos import Client

CRORE = 10_000_000


def crore(value):
    return "not reported" if value is None else f"{value / CRORE:,.0f}"


def main(symbol):
    api = Client()

    print(f"{symbol}: quarterly results, Rs crore")
    for p in api.financials(symbol, period_type="quarterly", limit=5)["data"]["periods"]:
        income = p["income"]
        print(f"  {p['period_end']}  revenue {crore(income['revenue'])}  profit {crore(income['net_income'])}")
        print(f"    filing: {p['source_document_url']}")

    print("Shareholding, %")
    for q in api.shareholding(symbol, limit=4)["data"]["periods"]:
        print(f"  {q['period_end']}  promoter {q['promoter_pct']}  FII {q['fii_pct']}  DII {q['dii_pct']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "TCS")
