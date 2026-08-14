#!/usr/bin/env python3

"""Validate the UK Freelance Rates Dataset 2026 and repository structure."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "datasets" / "uk-freelance-rates-2026.csv"
JSON_PATH = ROOT / "datasets" / "uk-freelance-rates-2026.json"

COLUMNS = [
    "profession",
    "specialism",
    "experience_level",
    "hourly_rate_min",
    "hourly_rate_max",
    "daily_rate_min",
    "daily_rate_max",
    "currency",
    "market_scope",
    "last_reviewed",
]
RATE_FIELDS = [
    "hourly_rate_min",
    "hourly_rate_max",
    "daily_rate_min",
    "daily_rate_max",
]
LEVELS = ["Junior", "Mid", "Senior"]
PROFESSIONS = {
    "Software Developer": "Full-stack applications",
    "Web Developer": "Marketing and ecommerce websites",
    "Data Analyst": "Business intelligence and reporting",
    "UX Designer": "Product research and interaction design",
    "Graphic Designer": "Brand identity and marketing design",
    "Copywriter": "Web and conversion copy",
    "Photographer": "Commercial and brand photography",
    "Video Editor": "Marketing and social video",
    "Marketing Consultant": "Growth strategy and campaigns",
    "Business Consultant": "Strategy and operations",
}
REQUIRED_FILES = [
    ".github/workflows/validate.yml",
    "CONTRIBUTING.md",
    "LICENSE",
    "README.md",
    "SECURITY.md",
    "datasets/uk-freelance-rates-2026.csv",
    "datasets/uk-freelance-rates-2026.json",
    "methodology/freelance-rates-methodology.md",
    "scripts/validate_data.py",
]
REQUIRED_README_LINKS = [
    "https://poundkit.co.uk/",
    "https://poundkit.co.uk/freelance-rate-calculator/",
    "https://poundkit.co.uk/open-calculator-library/",
]


def fail(message: str) -> None:
    raise ValueError(message)


def normalise_record(record: dict[str, Any], source: str) -> dict[str, Any]:
    if list(record.keys()) != COLUMNS:
        fail(f"{source}: expected columns {COLUMNS}, got {list(record.keys())}")

    normalised = dict(record)
    for field in ["profession", "specialism", "experience_level", "currency", "market_scope", "last_reviewed"]:
        value = normalised[field]
        if not isinstance(value, str) or not value.strip():
            fail(f"{source}: {field} must be a non-empty string")
        normalised[field] = value.strip()

    for field in RATE_FIELDS:
        value = normalised[field]
        if isinstance(value, bool):
            fail(f"{source}: {field} must be an integer")
        try:
            parsed = int(value)
        except (TypeError, ValueError):
            fail(f"{source}: {field} must be an integer")
        if str(value).strip() != str(parsed) and not isinstance(value, int):
            fail(f"{source}: {field} must use a whole-number value")
        if parsed <= 0:
            fail(f"{source}: {field} must be greater than zero")
        normalised[field] = parsed

    if normalised["profession"] not in PROFESSIONS:
        fail(f"{source}: unexpected profession {normalised['profession']!r}")
    if normalised["specialism"] != PROFESSIONS[normalised["profession"]]:
        fail(f"{source}: unexpected specialism for {normalised['profession']}")
    if normalised["experience_level"] not in LEVELS:
        fail(f"{source}: unexpected experience level {normalised['experience_level']!r}")
    if normalised["currency"] != "GBP":
        fail(f"{source}: currency must be GBP")
    if normalised["market_scope"] != "UK":
        fail(f"{source}: market_scope must be UK")
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", normalised["last_reviewed"]):
        fail(f"{source}: last_reviewed must use YYYY-MM format")
    if normalised["last_reviewed"] != "2026-08":
        fail(f"{source}: last_reviewed must be 2026-08 for this release")
    if normalised["hourly_rate_min"] > normalised["hourly_rate_max"]:
        fail(f"{source}: hourly minimum exceeds maximum")
    if normalised["daily_rate_min"] > normalised["daily_rate_max"]:
        fail(f"{source}: daily minimum exceeds maximum")

    return normalised


def validate_collection(records: list[dict[str, Any]], source: str) -> list[dict[str, Any]]:
    expected_count = len(PROFESSIONS) * len(LEVELS)
    if len(records) != expected_count:
        fail(f"{source}: expected {expected_count} records, got {len(records)}")

    normalised = [
        normalise_record(record, f"{source} row {index}")
        for index, record in enumerate(records, start=1)
    ]
    keys = [(record["profession"], record["specialism"], record["experience_level"]) for record in normalised]
    if len(keys) != len(set(keys)):
        fail(f"{source}: duplicate profession/specialism/experience records")

    expected_keys = {
        (profession, specialism, level)
        for profession, specialism in PROFESSIONS.items()
        for level in LEVELS
    }
    if set(keys) != expected_keys:
        fail(f"{source}: missing or unexpected profession and experience combinations")

    level_order = {level: index for index, level in enumerate(LEVELS)}
    for profession in PROFESSIONS:
        profession_rows = sorted(
            (record for record in normalised if record["profession"] == profession),
            key=lambda record: level_order[record["experience_level"]],
        )
        for previous, current in zip(profession_rows, profession_rows[1:]):
            for field in RATE_FIELDS:
                if current[field] < previous[field]:
                    fail(f"{source}: {field} decreases with experience for {profession}")

    return normalised


def validate_csv() -> list[dict[str, Any]]:
    with CSV_PATH.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != COLUMNS:
            fail(f"CSV: expected header {COLUMNS}, got {reader.fieldnames}")
        records = list(reader)
    return validate_collection(records, "CSV")


def validate_json() -> list[dict[str, Any]]:
    with JSON_PATH.open(encoding="utf-8") as file:
        document = json.load(file)

    if not isinstance(document, dict):
        fail("JSON: root must be an object")
    expected_metadata = {
        "name": "UK Freelance Rates Dataset 2026",
        "currency": "GBP",
        "market_scope": "UK",
        "last_reviewed": "2026-08",
        "disclaimer": "These are benchmark ranges, not guaranteed market prices.",
    }
    for key, expected_value in expected_metadata.items():
        if document.get(key) != expected_value:
            fail(f"JSON: {key} must be {expected_value!r}")
    if document.get("version") != "2026.08":
        fail("JSON: version must be 2026.08")
    if not isinstance(document.get("description"), str) or not document["description"].strip():
        fail("JSON: description must be a non-empty string")
    if not isinstance(document.get("records"), list):
        fail("JSON: records must be an array")

    return validate_collection(document["records"], "JSON")


def validate_repository() -> None:
    missing = [relative_path for relative_path in REQUIRED_FILES if not (ROOT / relative_path).is_file()]
    if missing:
        fail(f"Repository: missing required files: {missing}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    missing_links = [link for link in REQUIRED_README_LINKS if link not in readme]
    if missing_links:
        fail(f"README: missing required links: {missing_links}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=["csv", "json", "repository", "all"], nargs="?", default="all")
    args = parser.parse_args()

    if args.check == "csv":
        records = validate_csv()
        print(f"CSV validation passed: {len(records)} records")
        return
    if args.check == "json":
        records = validate_json()
        print(f"JSON validation passed: {len(records)} records")
        return
    if args.check == "repository":
        validate_repository()
        print("Repository structure and README link validation passed")
        return

    csv_records = validate_csv()
    json_records = validate_json()
    validate_repository()
    if csv_records != json_records:
        fail("CSV and JSON records do not match exactly")
    print(f"All validations passed: {len(csv_records)} matching records")


if __name__ == "__main__":
    main()
