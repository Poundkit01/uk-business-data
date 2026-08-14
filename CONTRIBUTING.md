# Contributing

Contributions that improve the accuracy, clarity, coverage, or maintainability of UK Business Data are welcome.

## Local setup

Clone the repository:

```sh
git clone https://github.com/Poundkit01/uk-business-data.git
cd uk-business-data
```

The validation script uses only the Python standard library. Python 3.11 or newer is recommended.

## Propose a data improvement

1. Create a focused branch from `main`.
2. Explain the reason for the proposed change and the assumptions behind it.
3. Update both the CSV and JSON representations.
4. Update the methodology when the scope, construction, or limitations change.
5. Run the validation command.
6. Commit the change and open a pull request against `main`.

Do not present benchmarks as official statistics or survey findings without an appropriate, reviewable source and methodology. Do not invent sample sizes. Do not add personal, confidential, or client-identifiable data.

## Validate the repository

Run all checks from the repository root:

```sh
python3 scripts/validate_data.py all
```

The validator checks required files, README links, schema, row grain, duplicates, allowed values, rate ranges, experience-level progression, and agreement between CSV and JSON.

## Pull request guidance

Keep each pull request narrowly scoped. Describe what changed, why it is useful, how the benchmark was formed, and which validation checks passed. Data changes should be easy for a reviewer to reproduce and understand.

For security-sensitive reports, follow [SECURITY.md](SECURITY.md) rather than opening a public issue.
