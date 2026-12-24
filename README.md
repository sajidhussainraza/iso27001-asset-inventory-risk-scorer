<p align="center">
  <img src="assets/logo.png" alt="Cyber Legends official logo" width="220">
</p>

<h1 align="center">ISO 27001 Asset Inventory Risk Scorer</h1>

<p align="center">Score information assets by likelihood, impact and CIA criticality, and flag inventory gaps for ISO/IEC 27001:2022 Annex A.5.9.</p>

<p align="center"><strong>Cyber Legends, Lahore</strong> | Imagin The Possibility | <a href="https://cyberlegends.org">cyberlegends.org</a></p>

![Example output overview](assets/overview.svg)

## Why this exists

Asset inventories often exist as flat spreadsheets with no risk ordering. This tool turns the inventory into a ranked risk view and surfaces assets missing an owner or classification before an auditor does.

## Features

- Risk score from likelihood x impact (1-5 scales) with Low to Critical bands
- CIA criticality from the highest of confidentiality, integrity, availability
- Flags assets with no owner or no classification
- Ranked top risks and average risk across the inventory
- Pure Python standard library, no network calls, no data leaves your machine
- Library API (`analyze`) plus a command line interface
- Bundled sample data and a runnable example

## Mapping

ISO/IEC 27001:2022 Annex A.5.9 (inventory of information and other associated assets), A.5.12 (classification), Clause 6.1.2 (risk assessment).

## Install

```bash
git clone <this-repository>
cd iso27001-asset-inventory-risk-scorer
pip install -e .
```

Python 3.9 or newer. No third party dependencies.

## Usage

```bash
PYTHONPATH=src python -m iso27001_asset_risk examples/sample.json
# or, after install:
iso27001-asset-inventory-risk-scorer examples/sample.json --output results.json
# or run the bundled example:
python examples/run_example.py
```

Library use:

```python
import json
from iso27001_asset_risk import analyze

data = json.load(open("examples/sample.json"))
print(analyze(data))
```

## Input format

`{"assets": [{"name": "CRM database", "owner": "IT", "classification": "Confidential", "likelihood": 3, "impact": 5, "confidentiality": 5, "integrity": 4, "availability": 4}]}`. Likelihood and impact are 1-5; CIA values are 1-5 and optional.

See `examples/sample.json` for a complete worked example.

## Output

JSON with per-asset scores sorted highest risk first, counts by risk level, average risk, top risks, and inventory gap lists.

## Tests

```bash
python -m unittest discover -s tests -v
# or, if pytest is installed:
python -m pytest
```

## Security

See [SECURITY.md](SECURITY.md). Report vulnerabilities privately to
info@cyberlegends.org.

## License

MIT. See [LICENSE](LICENSE).

## About Cyber Legends

Built by Cyber Legends, Lahore, a cybersecurity training, services and
solutions provider. Explore trainings and services at
[cyberlegends.org](https://cyberlegends.org). #CyberLegends
