"""OpenCorporates scraper API: DataGuru Python SDK example.

Runs DataGuru's OpenCorporates APIs and prints the JSON they return:
  - OpenCorporates Company Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py opencorporates-company-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def opencorporates_company_details(dg):
    """OpenCorporates Company Details: Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered address, agent, industry codes, previous names, controlling and parent companies, subsidiaries, branches, control statements, trademarks, gazette notices and similarly named companies."""
    return dg.call(
        "opencorporates-company-details",
        company_url="https://opencorporates.com/companies/gb/00002065",
    )


EXAMPLES = {
    "opencorporates-company-details": opencorporates_company_details,
}
DEFAULT = ['opencorporates-company-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
