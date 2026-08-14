# UK Business Data

[![Validate datasets](https://github.com/Poundkit01/uk-business-data/actions/workflows/validate.yml/badge.svg)](https://github.com/Poundkit01/uk-business-data/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/github/license/Poundkit01/uk-business-data)](LICENSE)

Open datasets and benchmarks for UK freelancers and small businesses.

This repository publishes transparent, reusable data assets from PoundKit. The datasets are intended for planning, comparison, research, prototypes, and data-driven tools—not as official statistics or guaranteed market prices.

**Official PoundKit links:** [Website](https://poundkit.co.uk/) · [Open Calculator Library](https://poundkit.co.uk/open-calculator-library/)

## Available datasets

### UK Freelance Rates Dataset 2026

Benchmark hourly and daily rate ranges for ten UK freelance professions at Junior, Mid, and Senior experience levels.

- [CSV dataset](datasets/uk-freelance-rates-2026.csv)
- [JSON dataset](datasets/uk-freelance-rates-2026.json)
- [Methodology and limitations](methodology/freelance-rates-methodology.md)

The initial release contains 30 records. All rates use GBP, the market scope is the UK, and the review period is August 2026.

These are editorial benchmark ranges for planning and comparison. They are not official statistics, survey estimates, or guaranteed market prices.

## Dataset schema

| Field | Description |
| --- | --- |
| `profession` | Broad freelance profession |
| `specialism` | Representative area of work within the profession |
| `experience_level` | `Junior`, `Mid`, or `Senior` |
| `hourly_rate_min` | Lower hourly benchmark in GBP |
| `hourly_rate_max` | Upper hourly benchmark in GBP |
| `daily_rate_min` | Lower daily benchmark in GBP |
| `daily_rate_max` | Upper daily benchmark in GBP |
| `currency` | ISO-style currency code (`GBP`) |
| `market_scope` | Geographic market (`UK`) |
| `last_reviewed` | Review month in `YYYY-MM` format |

Each record represents one profession, specialism, and experience-level combination.

## How to use the data

Use the CSV file with spreadsheets, databases, Python, R, or other analytical tools. For example:

```python
import csv

with open("datasets/uk-freelance-rates-2026.csv", newline="", encoding="utf-8") as file:
    rates = list(csv.DictReader(file))

senior_rates = [row for row in rates if row["experience_level"] == "Senior"]
```

Use the JSON file in websites, APIs, Node.js applications, or static builds:

```js
import ratesDataset from "./datasets/uk-freelance-rates-2026.json" with { type: "json" };

const uxRates = ratesDataset.records.filter(
  (record) => record.profession === "UX Designer",
);
```

Do not treat the top or bottom of a range as a quote or pricing recommendation. Read the [methodology](methodology/freelance-rates-methodology.md) before using the data in published analysis or commercial decisions.

## Methodology

The benchmark methodology documents the dataset's purpose, construction, assumptions, and limitations. It also explains how experience, specialisation, client type, location, and project complexity can change freelance pricing.

The CSV and JSON representations are validated against the same schema and checked for matching records in continuous integration.

## Related tools

- [PoundKit Freelance Rate Calculator](https://poundkit.co.uk/freelance-rate-calculator/)
- [PoundKit Open Calculator Library](https://poundkit.co.uk/open-calculator-library/)

## About PoundKit

PoundKit provides free UK business calculators, invoice tools and templates for freelancers, sole traders and small businesses.

Visit [poundkit.co.uk](https://poundkit.co.uk/) for free planning tools and practical business resources.

## Contributing

Corrections and well-supported additions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the data-quality requirements and validation workflow. Report security concerns according to [SECURITY.md](SECURITY.md).

## License

Licensed under the [MIT License](LICENSE). Copyright © 2026 PoundKit.
