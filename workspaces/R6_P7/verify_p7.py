"""Reconcile the three P7 Desktop exports to M1's fixed transaction file."""

import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
import zipfile
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify_cw3_repo import count_english_words, extract_textbox_text


M1 = "0c89954ef99ae74379c21cec4a8cf9951b290b58"
CSV_PATH = "workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv"
CSV_SHA = "d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56"
MODEL_SHA = "af829ddc7bd5f4866cff06e78529d9604c9cdf51f789632c12cacba64be9db04"


def two_places(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def reconcile(raw):
    if hashlib.sha256(raw).hexdigest() != CSV_SHA:
        raise ValueError("Input CSV differs from the fixed M1 export")
    country, monthly, category = [defaultdict(lambda: [0, Decimal(0)]) for _ in range(3)]
    identifiers = set()
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        transaction = row["TRANSACTION NUMBER (T#)"]
        if not transaction or transaction in identifiers:
            raise ValueError(f"Missing or duplicate transaction ID: {transaction!r}")
        identifiers.add(transaction)
        date, amount = row["DATE"][:10], Decimal(row["AMOUNT"])
        for scope in (row["COUNTRY"], "All"):
            groups = [country[(scope,)], category[(scope, row["CATEGORY"])]]
            if "2017-07-01" <= date < "2018-07-01":
                groups.append(monthly[(scope, date[:7])])
            for amounts in groups:
                amounts[0] += 1
                amounts[1] += amount

    checks = [
        ("Country_scope.csv", ["Country"], country),
        ("FY_monthly.csv", ["Country", "PostingMonth"], monthly),
        ("Category_detail.csv", ["Country", "Category"], category),
    ]
    for filename, columns, expected in checks:
        seen = set()
        with (HERE / "Evidence" / filename).open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                key = tuple(row[col] for col in columns)
                if key not in expected or key in seen:
                    raise ValueError(f"{filename}: unexpected or repeated key {key}")
                seen.add(key)
                count, net = expected[key]
                values = {"Transactions": count, "NetUSD": net, "AverageUSD": two_places(net / count)}
                if filename == "Country_scope.csv":
                    values["SpendSharePct"] = two_places(100 * net / country[("All",)][1])
                for field, value in values.items():
                    if Decimal(row[field]) != value:
                        raise ValueError(f"{filename}: {key} {field} was {row[field]}, expected {value}")
        if seen != expected.keys():
            raise ValueError(f"{filename}: missing {expected.keys() - seen}")
        print(f"PASS {filename}: {len(seen)} distinct groups")

    april = monthly[("All", "2018-04")][1]
    june = monthly[("All", "2018-06")][1]
    company_months = [net for (scope, _), (_, net) in monthly.items() if scope == "All"]
    if april != max(company_months) or two_places(100 * (april - june) / april) != Decimal("35.98"):
        raise ValueError("April peak or June change differs from the dashboard")


def check_report():
    with zipfile.ZipFile(HERE / "v1_P7.pbix") as archive:
        if hashlib.sha256(archive.read("DataModel")).hexdigest() != MODEL_SHA:
            raise ValueError("Embedded model differs from the fixed M1 model")
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le"))
    pages = [page for page in layout["sections"] if "Problem 7" in page["displayName"]]
    if len(pages) != 2:
        raise ValueError("Expected the P7 dashboard and its country drill-through page")
    word_counts = []
    for page in pages:
        text = []
        for container in page["visualContainers"]:
            visual = json.loads(container["config"])["singleVisual"]
            if visual["visualType"] == "textbox":
                text.append(extract_textbox_text(visual))
        word_counts.append(count_english_words(" ".join(text)))
    if not all(word_counts) or sum(word_counts) > 600:
        raise ValueError(f"P7 textbox word counts are {word_counts}")
    print(f"PASS M1 model and P7 text: {word_counts}, {sum(word_counts)} words in total")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", nargs="?", type=Path, help="Optional local copy of M1's fixed CSV")
    args = parser.parse_args()
    raw = args.csv_file.read_bytes() if args.csv_file else subprocess.check_output(
        ["git", "-C", str(ROOT), "show", f"{M1}:{CSV_PATH}"]
    )
    reconcile(raw)
    check_report()
