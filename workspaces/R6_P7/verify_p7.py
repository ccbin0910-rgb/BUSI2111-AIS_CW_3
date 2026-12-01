"""Reconcile the P7 desktop exports to M1's fixed transaction file."""

import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
import zipfile
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify_cw3_repo import count_english_words, extract_textbox_text


M1 = "b910c966ace096a7b970737e1e0260100275e9d3"
M2_BOOK_SHA = "f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272"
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



def check_groups(filename, keys, expected):
    seen = set()
    with (HERE / "Evidence" / filename).open(encoding="utf-8-sig", newline="") as rows:
        for row in csv.DictReader(rows):
            key = tuple(row[k] for k in keys)
            if key not in expected or key in seen:
                raise ValueError(f"{filename}: unexpected or duplicate group {key}")
            seen.add(key)
            for field, amount in expected[key].items():
                if Decimal(row[field]) != amount:
                    raise ValueError(f"{filename}: {key} {field} was {row[field]}, expected {amount}")
    if seen != expected.keys():
        raise ValueError(f"{filename}: missing groups {expected.keys() - seen}")
    print(f"PASS {filename}: {len(seen)} distinct groups")


@dataclass
class Spend:
    count: int = 0
    net: Decimal = Decimal(0)

    def add(self, amount):
        self.count += 1
        self.net += amount


def percent(value, total):
    return two_places(100 * Decimal(value) / total)


def check_m2(workbook, country, months):
    from openpyxl import load_workbook

    if hashlib.sha256(workbook.read_bytes()).hexdigest() != M2_BOOK_SHA:
        raise ValueError("The supplied workbook differs from M2's fixed release")
    book = load_workbook(workbook, read_only=True, data_only=True)
    checked_countries, checked_months = set(), set()
    try:
        for row in book["P6-P7 Evidence"].values:
            if not row:
                continue
            key = row[0]
            if key in country:
                check_set, target = checked_countries, country[key]
                company_net = sum(s.net for s in country.values())
                if two_places(Decimal(str(row[4])) * 100) != percent(target.net, company_net):
                    raise ValueError(f"M2 country spend share disagrees for {key}")
            elif isinstance(key, datetime):
                key = key.strftime("%Y-%m")
                check_set, target = checked_months, months[key]
            else:
                continue
            actual = tuple(Decimal(str(cell)) for cell in row[1:4])
            if key in check_set or actual != (target.count, target.net, two_places(target.net / target.count)):
                raise ValueError(f"M2 workbook discrepancy in {key}: {actual}")
            check_set.add(key)
    finally:
        book.close()
    if checked_countries != country.keys() or checked_months != months.keys():
        raise ValueError("M2 workbook coverage differs from the source")
    print(f"PASS fixed M2 workbook: {len(checked_countries)} country and {len(checked_months)} posting-month rows")


def reconcile_seminar(raw, workbook):
    country, months, states, cities = [defaultdict(Spend) for _ in range(4)]
    signed = defaultdict(lambda: defaultdict(Spend))
    june_airline_credits = {}
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        amount = Decimal(row["AMOUNT"])
        scope, month = row["COUNTRY"], row["DATE"][:7]
        country[scope].add(amount)
        months[month].add(amount)
        if scope == "USA":
            states[(row["STATE"],)].add(amount)
            cities[(row["STATE"], row["CITY"])].add(amount)
        if month in {"2018-04", "2018-06"}:
            group = signed[(month, row["CATEGORY"])]
            group["all"].add(amount)
            sign = "positive" if amount > 0 else "negative" if amount < 0 else "zero"
            group[sign].add(amount)
            if month == "2018-06" and row["CATEGORY"] == "AIRLINES" and amount < 0:
                key = (row["DATE"][:10], row["TRANSACTION NUMBER (T#)"], row["MERCHANT"])
                june_airline_credits[key] = {"CreditsUSD": amount}

    us = country["USA"]
    if (us.count, us.net) != (47791, Decimal("6626319.15")):
        raise ValueError("Recalculate the two fixed benchmark denominators used by the city visual")
    for filename, keys, groups in (("US_States.csv", ["State"], states), ("US_Cities.csv", ["State", "City"], cities)):
        expected = {
            key: {"Transactions": s.count, "NetUSD": s.net, "USPostingsPct": percent(s.count, us.count),
                  "USNetPct": percent(s.net, us.net)}
            for key, s in groups.items()
        }
        check_groups(filename, keys, expected)

    check_groups("June_Airline_Credits.csv", ["PostingDate", "TransactionID", "Merchant"], june_airline_credits)
    flow, by_category = {}, defaultdict(dict)
    for (month, category), buckets in signed.items():
        total, charge, credit, zero = (buckets[k] for k in ("all", "positive", "negative", "zero"))
        flow[(month, category)] = {
            "Transactions": total.count, "NetUSD": total.net, "ChargePostings": charge.count,
            "ChargesUSD": charge.net, "CreditPostings": credit.count, "CreditsUSD": credit.net,
            "ZeroPostings": zero.count,
        }
        by_category[category][month] = total.net
    check_groups("Posting_Drivers.csv", ["PostingMonth", "Category"], flow)
    decline = months["2018-04"].net - months["2018-06"].net
    bridge = {}
    for category, totals in by_category.items():
        april, june = totals.get("2018-04", Decimal(0)), totals.get("2018-06", Decimal(0))
        bridge[(category,)] = {
            "AprilNetUSD": april, "JuneNetUSD": june, "AprilMinusJuneUSD": april - june,
            "ShareOfNetDeclinePct": percent(april - june, decline),
        }
    check_groups("Category_Bridge.csv", ["Category"], bridge)
    if sum(row["AprilMinusJuneUSD"] for row in bridge.values()) != decline:
        raise ValueError("Category bridge does not explain the full company decline")
    ranked = sorted(bridge, key=lambda k: -bridge[k]["AprilMinusJuneUSD"])
    if [k[0] for k in ranked[:3]] != ["AIRLINES", "HOTELS/MOTELS/INNS/RESORT", "EATING PLACES, RESTAURANTS"]:
        raise ValueError("The categories shown in the two comparison charts do not match the three largest declines")
    if workbook:
        check_m2(workbook, country, months)


def check_report():
    with zipfile.ZipFile(HERE / "v1_P7.pbix") as archive:
        if hashlib.sha256(archive.read("DataModel")).hexdigest() != MODEL_SHA:
            raise ValueError("Embedded model differs from the fixed M1 model")
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le"))
    pages = [page for page in layout["sections"] if "Problem 7" in page["displayName"]]
    with zipfile.ZipFile(ROOT / "Assignment_3" / "Group Project Assignment 3 - POWER BI FILE.pbix") as starter:
        starter_pages = json.loads(starter.read("Report/Layout").decode("utf-16-le"))["sections"]
    if layout["sections"][:6] != starter_pages[:6]:
        raise ValueError("A page outside M6's scope has changed")
    if [p["displayName"] for p in pages] != [
        "Problem 7 Your own dashboard", "Problem 7 Country detail",
        "Problem 7 State and city", "Problem 7 Spending drivers",
    ]:
        raise ValueError("Expected all four P7 pages in viewing order")
    detail_filters = json.loads(pages[1]["filters"])
    country_filters = [f for f in detail_filters if f["expression"].get("Column", {}).get("Property") == "COUNTRY"]
    if len(country_filters) != 1 or "filter" in country_filters[0]:
        raise ValueError("Country drill-through must accept either country without a saved value")
    if not any(pod.get("boundSection") == pages[1]["name"] and country_filters[0]["name"] in pod.get("parameters", "")
               for pod in layout.get("pods", [])):
        raise ValueError("Missing COUNTRY drill-through binding")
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
    parser.add_argument("--m2-workbook", type=Path, help="Also check both countries and all 21 months in M2’s fixed workbook (openpyxl)")
    args = parser.parse_args()
    raw = args.csv_file.read_bytes() if args.csv_file else subprocess.check_output(
        ["git", "-C", str(ROOT), "show", f"{M1}:{CSV_PATH}"]
    )
    reconcile(raw)
    reconcile_seminar(raw, args.m2_workbook)
    check_report()
