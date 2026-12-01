#!/usr/bin/env python3
"""Recompute CW3 checks from M1's full CSV, then compare with fixed reference exports."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("exports", type=Path, help="Folder containing M1's original Baseline_Summary_Exports files")
parser.add_argument("output", type=Path, help="Path to write the calculated JSON")
args = parser.parse_args()

def read(name):
    with (args.exports / name).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

def summarize(records, key):
    result = defaultdict(lambda: [0, Decimal("0"), Decimal("0")])
    for record in records:
        group = result[key(record)]
        group[0] += 1
        group[1] += Decimal(record["AMOUNT"])
        group[2] += Decimal(record["TAX"])
    return result

def reference(name, key, fields):
    rows = read(name)
    indexed = {row[key]: [Decimal(row[field]) for field in fields] for row in rows}
    if len(indexed) != len(rows):
        raise ValueError(f"Duplicate {key} in {name}")
    return indexed

def compare(calculated, published):
    return sorted(key for key in calculated.keys() | published.keys()
                  if calculated.get(key) != published.get(key))

source_name = "TRANSACTIONS_full.csv"
rows = read(source_name)
assert rows and all(all(value and value.strip() for value in row.values()) for row in rows)
assert len({row["TRANSACTION NUMBER (T#)"] for row in rows}) == len(rows)
source_hash = hashlib.sha256((args.exports / source_name).read_bytes()).hexdigest()
category = summarize(rows, lambda row: row["CATEGORY"])
country = summarize(rows, lambda row: row["COUNTRY"])
month = summarize(rows, lambda row: row["DATE"][:7])
total = sum(group[1] for group in category.values())
tax = sum(group[2] for group in category.values())
holders = len({row["EMPID"] for row in rows})
airline_returns = [row for row in rows if row["CATEGORY"] == "AIRLINES" and Decimal(row["AMOUNT"]) < 0]
return_by_employee = summarize(airline_returns, lambda row: row["EMPID"])
qualified = {key: group[:2] for key, group in return_by_employee.items() if group[0] >= 3}
airline_details = sorted((row for row in airline_returns if row["EMPID"] in qualified),
                         key=lambda row: (-qualified[row["EMPID"]][0], row["DATE"], row["TRANSACTION NUMBER (T#)"]))
fiscal_rows = [row for row in rows if "2017-07-01" <= row["DATE"] < "2018-07-01"]
fy = summarize(fiscal_rows, lambda row: row["EMPID"])
overlimit = {key: group + [group[1] - 50000] for key, group in fy.items() if group[1] > 50000}
scatter = {key: group for key, group in category.items() if group[0] >= 100}
fields = ["Transactions", "TotalAmount", "TotalTax"]
m1_category = reference("02_Category_Summary.csv", "CATEGORY", fields)
m1_airline = reference("04c_Airline_Return_Employees_Qualified.csv", "EMPID", ["Returns", "ReturnAmount"])
m1_fy = reference("05_FY17_18_All_Employees.csv", "EMPID", fields)
m1_over = reference("05b_FY17_18_OverLimit.csv", "EMPID", fields + ["OVERSPENT"])
m1_country = reference("03_Country_Summary.csv", "COUNTRY", fields)
m1_scatter = reference("07_Scatter_Expected.csv", "CATEGORY", fields)
global_values = [len(rows), total, total / len(rows), holders, tax, total + tax]
m1_global = [Decimal(read("01_Global_Summary.csv")[0][k]) for k in
             ("Rows", "TotalAmount", "AverageAmount", "Cardholders", "TotalTax", "AmountPlusTax")]
checks = {"global": [] if global_values == m1_global else ["P1 mismatch"],
          "category": compare(category, m1_category), "airline": compare(qualified, m1_airline),
          "fiscal_employees": compare(fy, m1_fy), "overlimit": compare(overlimit, m1_over),
          "country": compare(country, m1_country), "scatter": compare(scatter, m1_scatter)}
assert not any(checks.values()), checks
m1_over_rows = read("05b_FY17_18_OverLimit.csv")
assert [r["EMPID"] for r in m1_over_rows] == sorted(overlimit, key=lambda k: (-overlimit[k][-1], k))
payload = {
    "hash": source_hash, "global": global_values, "m1_global": m1_global, "fy_tx": len(fiscal_rows),
    "category": sorted(([k, *a, *m1_category[k]] for k, a in category.items()), key=lambda r: (-r[1], r[0])),
    "qualified": sorted(([k, *a, *m1_airline[k]] for k, a in qualified.items()), key=lambda r: (-r[1], r[0])),
    "airline_details": [[r[k] for k in ["EMPID", "TRANSACTION NUMBER (T#)", "MERCHANT", "DATE", "AMOUNT"]]
                        for r in airline_details],
    "fiscal": sorted(([k, *a, *m1_fy[k]] for k, a in fy.items()), key=lambda r: (-r[2], r[0])),
    "overlimit_count": len(overlimit),
    "country": [[k, *country[k]] for k in sorted(country)], "month": [[k, *month[k]] for k in sorted(month)],
    "scatter": sorted(([k, *a] for k, a in scatter.items()), key=lambda r: (-r[2], r[0])),
    "checks": checks,
}
args.output.write_text(json.dumps(payload, default=float, indent=2) + "\n", encoding="utf-8")
