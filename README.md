# Indian stock market API (NSE and BSE)

REST API for Indian company data: financial statements, shareholding patterns, exchange filings, corporate actions, FII/DII flows, stock screens and end-of-day prices for NSE and BSE companies. Every answer names its source and date, and each financial period links to the filing it was read from.

By [DalalOS](https://dalalos.in/data-api). Free plan, no card. Python client on [PyPI](https://pypi.org/project/dalalos/), and a [Postman collection](postman/) with 110 ready requests.

**Using Claude, ChatGPT or Cursor instead of code?** You don't need an API key: use the [DalalOS MCP server](https://github.com/BeyondNoww/DalalOS-Indian-Stock-Research).

## Get started

1. [Create a free API key](https://dalalos.in/dashboard/keys).
2. Send it as a Bearer token:

```bash
export DALALOS_API_KEY="<your key>"

curl -H "Authorization: Bearer $DALALOS_API_KEY" \
  "https://mcp.dalalos.in/v1/stocks/TCS/financials?period_type=quarterly&limit=5"
```

Or in Python:

```bash
pip install dalalos
```

```python
from dalalos import Client

api = Client()  # reads DALALOS_API_KEY
for p in api.financials("TCS", period_type="quarterly", limit=5)["data"]["periods"]:
    print(p["period_end"], p["income"]["revenue"], p["income"]["net_income"], p["source_document_url"])
```

A company can be an NSE symbol, an ISIN or a BSE code.

## Example: five quarters and who owns the company

[`examples/quarterly_results.py`](examples/quarterly_results.py), run on 30 Dec 2026 (filing links left out here):

```text
TCS: quarterly results, Rs crore
  2026-09-30  revenue 73,188  profit 13,934
  2026-06-30  revenue 72,275  profit 13,420
  2026-03-31  revenue 70,698  profit 13,784
  2025-12-31  revenue 67,087  profit 10,720
  2025-09-30  revenue 65,799  profit 12,131
Shareholding, %
  2026-09-30  promoter 71.77  FII 9.01  DII 13.57
  2026-06-30  promoter 71.77  FII 9.06  DII 13.47
  2026-03-31  promoter 71.77  FII 9.66  DII 13.41
  2025-12-31  promoter 71.77  FII 10.37  DII 12.87
```

## What you can get

| Data | Route |
| --- | --- |
| Profit and loss, balance sheet, cash flow, segments | `GET /stocks/{q}/financials` |
| Promoter, FII, DII and public holding | `GET /stocks/{q}/shareholding` |
| Promoter pledge | `GET /stocks/{q}/pledge-trend` |
| Exchange announcements with the filing PDF | `GET /stocks/{q}/events` |
| Annual reports, presentations, call transcripts | `GET /stocks/{q}/documents` |
| Dividends, splits, bonuses, buybacks | `GET /stocks/{q}/corporate-actions` |
| Insider trades | `GET /insider-trades` |
| FII and DII flows | `GET /market-fii-dii-flow` |
| Companies that match your conditions | `POST /screen/query` |
| Filings added or revised since a time | `GET /changes/financials` |
| End-of-day price history | `GET /stocks/{q}/price-history` |

Every route is in the [API reference](https://dalalos.in/docs/rest-api) and the [OpenAPI spec](https://mcp.dalalos.in/v1/openapi.json).

## Postman

1. In Postman, choose **Import** and paste this address:

   ```text
   https://raw.githubusercontent.com/BeyondNoww/indian-stock-market-api/main/postman/dalalos-indian-stock-market-api.postman_collection.json
   ```

2. Open the collection's **Variables** tab and paste your key into `apiKey`.
3. Send **Financial statements** in the **Stocks** folder.

Send requests one at a time: each uses credits, and **Filing extract** can also queue document processing.

The collection is built from the live spec with `python3 scripts/build_postman.py`.

## Good to know

- Prices are end-of-day, not live.
- How much history you get depends on your [plan](https://dalalos.in/pricing) and on the company.
- Showing the data to other people needs a plan that allows it: [display rights](https://dalalos.in/docs/display-rights).
- DalalOS returns reported figures and mechanically computed ratios. It gives no buy or sell calls and is not investment advice.
- DalalOS is independent and not affiliated with NSE or BSE.

## Help

Start with the [Python quickstart](https://dalalos.in/docs/python-quickstart), the [JavaScript quickstart](https://dalalos.in/docs/javascript-quickstart) or the [recipes](https://dalalos.in/docs/recipes). For anything wrong or missing, open an issue here.

The code in this repository is MIT licensed. The data is covered by the [DalalOS terms](https://dalalos.in/terms).
