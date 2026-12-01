"""Reconcile the P7 desktop exports to M1's fixed transaction file."""

import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
import zipfile
from collections import Counter, defaultdict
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

    lodging_count, lodging_net = category[("INT", "LODGING-HOTELS,MOTELS,RESORTS-NOT CLASSIFIED")]
    if (lodging_count, lodging_net, percent(lodging_net, country[("INT",)][1])) != (
        146, Decimal("68404.67"), Decimal("27.36")
    ):
        raise ValueError("The international lodging benchmark differs from the right-hand analysis")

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
        raise ValueError("The categories shown in the April–June comparison table do not match the three largest declines")
    if (bridge[("AIRLINES",)]["ShareOfNetDeclinePct"], decline) != (Decimal("68.83"), Decimal("146680.31")):
        raise ValueError("The airline contribution to the company decline differs from the analysis")
    airline = flow[("2018-06", "AIRLINES")]
    if (airline["ChargePostings"], airline["ChargesUSD"], airline["CreditPostings"],
        airline["CreditsUSD"], airline["NetUSD"]) != (
        40, Decimal("9526.13"), 2, Decimal("-13067.12"), Decimal("-3540.99")
    ):
        raise ValueError("The June airline charges and credits differ from the analysis")
    count_order = sorted(states, key=lambda state: -states[state].count)
    value_order = sorted(states, key=lambda state: -states[state].net)
    if count_order[4] != ("TX",) or value_order[1] != ("TX",):
        raise ValueError("Texas posting and net-spend ranks differ from the analysis")
    if (percent(states[("IL",)].count, us.count), percent(states[("IL",)].net, us.net)) != (
        Decimal("51.84"), Decimal("38.24")
    ):
        raise ValueError("The Illinois shares differ from the analysis")
    if workbook:
        check_m2(workbook, country, months)


def check_report():
    with zipfile.ZipFile(HERE / "v1_P7.pbix") as archive:
        if hashlib.sha256(archive.read("DataModel")).hexdigest() != MODEL_SHA:
            raise ValueError("Embedded model differs from the fixed M1 model")
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le"))
    with zipfile.ZipFile(ROOT / "Assignment_3" / "Group Project Assignment 3 - POWER BI FILE.pbix") as starter:
        official = json.loads(starter.read("Report/Layout").decode("utf-16-le"))["sections"]
    pages = layout["sections"]
    if len(pages) != 7 or pages[:6] != official[:6]:
        raise ValueError("Expected the six official P1–P6 pages and exactly one P7 page")
    page, template = pages[-1], official[6]
    for key in ("name", "displayName", "ordinal", "width", "height", "displayOption", "filters"):
        if page[key] != template[key]:
            raise ValueError(f"Official primary P7 page differs at {key}")
    if json.loads(layout["config"])["activeSectionIndex"] != 6:
        raise ValueError("The file must open on the single P7 dashboard")
    if any(p.get("boundSection") not in {s["name"] for s in pages} for p in layout.get("pods", [])):
        raise ValueError("A drill-through binding still targets a removed page")

    original = template["visualContainers"][0]
    original_cfg = json.loads(original["config"])
    boxes = [(box, json.loads(box["config"])) for box in page["visualContainers"]]
    right = [(box, cfg) for box, cfg in boxes if cfg["name"] == original_cfg["name"]]
    if len(right) != 1:
        raise ValueError("The original right-hand analysis textbox is missing or duplicated")
    right_box, right_cfg = right[0]
    # Compare the complete native textbox, including margins, position, style and tab order,
    # after accounting for its one intended change, the English paragraphs.
    right_text = extract_textbox_text(right_cfg["singleVisual"])
    paragraphs = original_cfg["singleVisual"]["objects"]["general"][0]["properties"]["paragraphs"]
    right_cfg["singleVisual"]["objects"]["general"][0]["properties"]["paragraphs"] = paragraphs
    if right_cfg != original_cfg or {k:v for k,v in right_box.items() if k != "config"} != {
        k:v for k,v in original.items() if k != "config"
    }:
        raise ValueError("The official right-hand textbox shell or formatting differs")

    left = [(box, cfg["singleVisual"]) for box, cfg in boxes if box is not right_box]
    if Counter(vis["visualType"] for _, vis in left) != {"tableEx": 5, "clusteredBarChart": 2, "lineChart": 1, "textbox": 1}:
        raise ValueError("Expected the header and eight native data visuals on the left")
    us_only = 0
    words = count_english_words(right_text)
    for i, (box, vis) in enumerate(left):
        x, y, w, h = (box[k] for k in ("x", "y", "width", "height"))
        if min(x, y) < 0 or min(w, h) <= 0 or x+w > right_box["x"] or y+h > page["height"]:
            raise ValueError("A left-hand visual exceeds the official analysis boundary or page")
        for other, _ in left[:i]:
            if (x < other["x"] + other["width"] and other["x"] < x+w and
                y < other["y"] + other["height"] and other["y"] < y+h):
                raise ValueError("Two left-hand visuals overlap")
        for item in json.loads(box.get("filters") or "[]"):
            if item["expression"].get("Column", {}).get("Property") == "COUNTRY":
                values = item["filter"]["Where"][0]["Condition"]["In"]["Values"]
                if values != [[{"Literal": {"Value": "'USA'"}}]]:
                    raise ValueError("An unexpected saved country restriction exists")
                us_only += 1
        if vis["visualType"] == "textbox":
            words += count_english_words(extract_textbox_text(vis))
    if us_only != 3 or any(label not in right_text for label in ("Country mix", "US review coverage", "Fiscal year-end")):
        raise ValueError("Check the geographic scope or the three English analysis paragraphs")
    if words > 600:
        raise ValueError(f"The P7 textboxes contain {words} words")
    print("PASS official one-page layout, native right textbox, 8 data visuals, USA geography and fixed M1 model")
    print(f"PASS English textbox words: {count_english_words(right_text)} on the right, {words} across P7")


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
