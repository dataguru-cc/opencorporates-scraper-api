# OpenCorporates Scraper API

Scrape OpenCorporates with a JSON API. This repo has working Python examples for DataGuru's OpenCorporates scraper API: OpenCorporates Company Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## OpenCorporates APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [OpenCorporates Company Details](#opencorporates-company-details) | Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered address, agent, industry codes, previous names, controlling and parent companies, subsidiaries, branches, control statements, trademarks, gazette notices and similarly named companies. | $0.0008 | [https://dataguru.cc/apis/opencorporates-company-details/](https://dataguru.cc/apis/opencorporates-company-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/opencorporates-scraper-api.git
cd opencorporates-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py opencorporates-company-details
```

## Examples

Every example covers all 1 OpenCorporates API. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O opencorporates.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### OpenCorporates Company Details

Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered address, agent, industry codes, previous names, controlling and parent companies, subsidiaries, branches, control statements, trademarks, gazette notices and similarly named companies.

- Endpoint: `POST https://api.dataguru.cc/api/v1/opencorporates/companies/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/opencorporates-company-details/
- Documentation: https://dataguru.cc/documentation/opencorporates-company-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Full OpenCorporates company URL (e.g. https://opencorporates.com/companies/gb/00002065). |

**Response fields:** `url`, `jurisdiction_code`, `company_number`, `name`, `jurisdiction`, `status`, `company_type`, `incorporation_date`, `dissolution_date`, `branch`, `registered_address`, `agent_name`, `agent_address`, `controlling_company`, `other_identifiers`, `industry_codes`, `previous_names`, `alternative_names`, `latest_accounts_date`, `annual_return_last_made_up_date`, `officers_count`, `inactive_officers_count`, `attributes`, `login_required_fields`, `summary`, `record_groups`, `data_sections`, `similarly_named_total`, `similarly_named_companies`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opencorporates/companies/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://opencorporates.com/companies/gb/00002065"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "url": "https://opencorporates.com/companies/gb/00002065",
  "jurisdiction_code": "gb",
  "company_number": "00002065",
  "name": "LLOYDS BANK PLC",
  "jurisdiction": "United Kingdom",
  "status": "Active",
  "company_type": "Public Limited Company",
  "incorporation_date": null,
  "dissolution_date": null,
  "branch": null,
  "registered_address": {
    "lines": [
      "25 Gresham Street",
      "London",
      "EC2V 7HN",
      "United Kingdom"
    ],
    "full": "25 Gresham Street, London, EC2V 7HN, United Kingdom"
  },
  "agent_name": null,
  "agent_address": null,
  "controlling_company": {
    "name": "LLOYDS BANKING GROUP PLC",
    "url": "https://opencorporates.com/companies/gb/SC095000",
    "jurisdiction_code": "gb",
    "jurisdiction": "United Kingdom",
    "company_number": "SC095000",
    "inactive": false,
    "status_tags": [
      "active"
    ]
  },
  "other_identifiers": [
    {
      "label": "SEC CIK number: 1167831",
      "system": "SEC CIK number",
      "identifier": "1167831"
    }
  ],
  "industry_codes": [
    "64.19/1: Banks (UK SIC Classification 2007)",
    "64.19: Other monetary intermediation (European Community NACE Rev 2)",
    "6419: Other monetary intermediation (UN ISIC Rev 4)"
  ],
  "previous_names": [
    "LLOYDS TSB BANK PLC",
    "LLOYDS BANK PLC",
    "LLOYDS BANK LIMITED",
    "LLOYDS, BARNETTS AND BOSANQUETS BANK LIMITED",
    "LLOYDS BANKING COMPANY LIMITED"
  ],
  "alternative_names": [],
  "latest_accounts_date": "2025-12-31",
  "annual_return_last_made_up_date": "2016-05-09",
  "officers_count": 17,
  "inactive_officers_count": 100,
  "attributes": {
    "Company Number": "00002065",
    "Other Identifiers": "SEC CIK number: 1167831",
    "Status": "Active",
    "Incorporation Date": null,
    "Company Type": "Public Limited Company",
    "Jurisdiction": "United Kingdom",
    "Controlling Company": "LLOYDS BANKING GROUP PLC",
    "Registered Address": [
      "25 Gresham Street",
      "London",
      "EC2V 7HN",
      "United Kingdom"
    ],
    "Industry Codes": [
      "64.19/1: Banks (UK SIC Classification 2007)",
      "64.19: Other monetary intermediation (European Community NACE Rev 2)",
      "6419: Other monetary intermediation (UN ISIC Rev 4)"
    ],
    "Latest Accounts Date": "2025-12-31",
    "Annual Return Last Made Up Date": "2016-05-09",
    "Previous Names": [
      "LLOYDS TSB BANK PLC",
      "LLOYDS BANK PLC",
      "LLOYDS BANK LIMITED",
      "LLOYDS, BARNETTS AND BOSANQUETS BANK LIMITED",
      "LLOYDS BANKING COMPANY LIMITED"
    ],
    "Directors / Officers": null,
    "Inactive Directors / Officers": null
  },
  "login_required_fields": [
    "Incorporation Date",
    "Directors / Officers",
    "Inactive Directors / Officers"
  ],
  "summary": "Free and open company data on United Kingdom company LLOYDS BANK PLC (company number 00002065), 25 Gresham Street, London, EC2V 7HN",
  "record_groups": [
    {
      "id": "gazette_notice_details",
      "heading": "UK Gazette Notices",
      "summary": "18 UK Gazette Notices, showing 10 most recently added",
      "total_records": 18,
      "items": [
        {
          "title": "UK Gazette Notice",
          "description": "T S Ref: BV21912994/1/DO NOTICE OF DISCLAIMER UNDER SECTION 1013 OF THE COMPANIES ACT 2006 DISCLAIMER OF WHOLE OF THE PROPERTY 1. In this Not...",
          "date": "London Gazette, 8 August 2019",
          "url": "https://opencorporates.com/data/70925804"
        },
        {
          "title": "UK Gazette Notice",
          "description": "In the High Court of Justice Insolvency and Companies List (ChD) MANCHESTER DISTRICT REGISTRY No CR-2019-000787 of 2019 In the Matter of FUTU...",
          "date": "London Gazette, 15 October 2019",
          "url": "https://opencorporates.com/data/73107149"
        }
      ]
    },
    {
      "id": "company_addresses",
      "heading": "Company Addresses",
      "summary": null,
      "total_records": 7,
      "items": [
        {
          "title": "Incident Address",
          "description": "HQ/Gresham Street/Lloyds TSB B, Lloyds TSB Bank Plc, 60 George Street, Luton, LU1 2BB, England",
          "date": null,
          "url": "https://opencorporates.com/data/1418057"
        },
        {
          "title": "Company Address",
          "description": "25 GRESHAM STREET, LONDON, EC2V 7HN, United Kingdom",
          "date": null,
          "url": "https://opencorporates.com/data/3679915"
        }
      ]
    },
    {
      "id": "financial_transactions",
      "heading": "Financial Transactions",
      "summary": "6 payments from government totalling £88,364",
      "total_records": 6,
      "items": [
        {
          "title": null,
          "description": "£35,381 from Ministry of Defence on 2010-08-24",
          "date": null,
          "url": "https://opencorporates.com/data/1304350"
        },
        {
          "title": null,
          "description": "£16,973 from Bristol City Council on 2010-10-14",
          "date": null,
          "url": "https://opencorporates.com/data/3989396"
        }
      ]
    }
  ],
  "data_sections": [
    {
      "id": "control_statement_subject",
      "heading": "Statements of control (relating to this company)",
      "columns": [
        "Date",
        "Description",
        "Mechanisms"
      ],
      "total_records": 81,
      "see_all_url": "https://opencorporates.com/companies/gb/00002065/statements/control_statement_subject",
      "login_required": false,
      "rows": [
        {
          "values": {
            "Date": "2026-05-29",
            "Description": "LLOYDS BANK PLC (United Kingdom) controls CURVE OS HOLDING LIMITED (United Kingdom)",
            "Mechanisms": "Share Ownership, Voting Rights, Right To Appoint And Remove Directors"
          },
          "companies": [
            {
              "name": "LLOYDS BANK PLC",
              "url": "https://opencorporates.com/companies/gb/00002065",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "00002065",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            },
            {
              "name": "CURVE OS HOLDING LIMITED",
              "url": "https://opencorporates.com/companies/gb/13619916",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "13619916",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/2263034145"
        },
        {
          "values": {
            "Date": "2023-08-10",
            "Description": "LLOYDS BANK PLC (United Kingdom) controls DUNSTAN INVESTMENTS (UK) LIMITED (United Kingdom)",
            "Mechanisms": "Share Ownership, Voting Rights, Right To Appoint And Remove Directors"
          },
          "companies": [
            {
              "name": "LLOYDS BANK PLC",
              "url": "https://opencorporates.com/companies/gb/00002065",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "00002065",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            },
            {
              "name": "DUNSTAN INVESTMENTS (UK) LIMITED",
              "url": "https://opencorporates.com/companies/gb/05890451",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "05890451",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/2285432717"
        }
      ]
    },
    {
      "id": "subsidiary_relationship_subject",
      "heading": "Subsidiaries",
      "columns": [],
      "total_records": 5,
      "see_all_url": null,
      "login_required": false,
      "rows": [
        {
          "values": {
            "column_1": "HBOS PLC (United Kingdom)",
            "column_2": "historic"
          },
          "companies": [
            {
              "name": "HBOS PLC",
              "url": "https://opencorporates.com/companies/gb/SC218813",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "SC218813",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/13051088"
        },
        {
          "values": {
            "column_1": "branch LLOYDS AMERICA SECURITIES CORPORATION (New York (US))",
            "column_2": "historic"
          },
          "companies": [
            {
              "name": "LLOYDS AMERICA SECURITIES CORPORATION",
              "url": "https://opencorporates.com/companies/us_ny/1031867",
              "jurisdiction_code": "us_ny",
              "jurisdiction": "New York (US)",
              "company_number": "1031867",
              "inactive": false,
              "status_tags": [
                "branch",
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/13051086"
        }
      ]
    },
    {
      "id": "trademark_registration",
      "heading": "Trademark registrations",
      "columns": [
        "Mark Text",
        "Image",
        "Register",
        "NICE classifications",
        "Registration Date"
      ],
      "total_records": 15,
      "see_all_url": "https://opencorporates.com/companies/gb/00002065/statements/trademark_registration",
      "login_required": false,
      "rows": [
        {
          "values": {
            "Mark Text": "LLOYDS BANKING GROUP",
            "Image": null,
            "Register": "United States Patent and Trademark Office",
            "NICE classifications": "9, 16, 35, 36",
            "Registration Date": "2019-12-24",
            "Expiry Date": null
          },
          "companies": [],
          "details_url": "https://opencorporates.com/statements/767646286"
        },
        {
          "values": {
            "Mark Text": "LLOYDS BANKING GROUP",
            "Image": null,
            "Register": "World Intellectual Property Organisation",
            "NICE classifications": "9, 16, 35, 36",
            "Registration Date": "2018-06-04",
            "Expiry Date": "2028-06-04"
          },
          "companies": [],
          "details_url": "https://opencorporates.com/statements/585408150"
        }
      ]
    }
  ],
  "similarly_named_total": 36,
  "similarly_named_companies": [
    {
      "name": "LLOYDS BANK PLC",
      "url": "https://opencorporates.com/companies/sg/S97FC5348G",
      "jurisdiction_code": "sg",
      "jurisdiction": "Singapore",
      "company_number": "S97FC5348G",
      "inactive": false,
      "status_tags": [
        "branch",
        "registered"
      ],
      "is_branch": true
    },
    {
      "name": "Lloyds Bank PLC",
      "url": "https://opencorporates.com/companies/be/0448315291",
      "jurisdiction_code": "be",
      "jurisdiction": "Belgium",
      "company_number": "0448315291",
      "inactive": false,
      "status_tags": [
        "branch",
        "situation_normale"
      ],
      "is_branch": true
    },
    {
      "name": "LLOYDS BANK PLC",
      "url": "https://opencorporates.com/companies/fr/838435501",
      "jurisdiction_code": "fr",
      "jurisdiction": "France",
      "company_number": "838435501",
      "inactive": false,
      "status_tags": [
        "branch",
        "actif"
      ],
      "is_branch": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenCorporates Company Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
