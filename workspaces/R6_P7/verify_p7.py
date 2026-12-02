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


def two_places(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


FACT_FIELDS = ("TRANSACTION NUMBER (T#)", "DATE", "AMOUNT", "TAX", "EMPID", "MERCHANT",
               "CATEGORY", "COUNTRY", "STATE", "CITY", "ZIP")
LABEL = "P7 category label"
SHORT_LABELS = {
    "AIRLINES": "Airlines",
    "HOTELS/MOTELS/INNS/RESORT": "Hotels",
    "EATING PLACES, RESTAURANTS": "Restaurants",
    "HEARING AIDS-SALES, SERVICE, SUPPLY STORES": "Hearing aids",
    "DIRECT MARKETING-OTHER DIRECT MARKETERS/NOT ELSEW.": "Direct marketing",
}


def facts_fingerprint(raw, check_label=False):
    """Stable comparison by transaction ID, preserving text and exact monetary value."""
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    expected = set(FACT_FIELDS) | ({LABEL} if check_label else set())
    if set(reader.fieldnames or []) != expected:
        raise ValueError("Unexpected fields in the transaction export")
    records, names = {}, {}
    for row in reader:
        key = row[FACT_FIELDS[0]]
        if not key or key in records:
            raise ValueError(f"Missing or duplicate transaction ID {key!r}")
        # Trim only ISO midnight on an export of the original date-only column.
        posted = datetime.fromisoformat(row["DATE"])
        if any((posted.hour, posted.minute, posted.second, posted.microsecond)):
            raise ValueError(f"{key} has a non-midnight posting timestamp")
        row["DATE"] = posted.date().isoformat()
        for field in ("AMOUNT", "TAX"):
            number = Decimal(row[field])
            if number != two_places(number):
                raise ValueError(f"{key} has sub-cent precision in {field}")
            row[field] = format(number, ".2f")
        category = row["CATEGORY"]
        label = SHORT_LABELS.get(category, category)
        if check_label and row[LABEL] != label:
            raise ValueError(f"Unexpected waterfall label for {category!r}")
        names[category] = label
        records[key] = [row[field] for field in FACT_FIELDS]
    if len(names) != len({value.casefold() for value in names.values()}):
        raise ValueError("Two distinct raw categories share a waterfall label")
    digest = hashlib.sha256()
    for key in sorted(records):
        line = json.dumps(records[key], ensure_ascii=False, separators=(",", ":"))
        digest.update((line + "\n").encode("utf-8"))
    return {"rows": len(records), "source_fields": len(FACT_FIELDS), "categories": len(names),
            "canonical_sha256": digest.hexdigest()}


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


def reconcile_merchants(raw):
    by_scope = defaultdict(lambda: defaultdict(Spend))
    edge_dates = {day: defaultdict(Spend) for day in ("2017-03-09", "2017-04-03", "2019-01-01")}
    united_receipt = None
    april_airlines = {}
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        merchant, amount = row["MERCHANT"], Decimal(row["AMOUNT"])
        day, area, ident = row["DATE"][:10], row["COUNTRY"], row["TRANSACTION NUMBER (T#)"]
        for country in ("All", area):
            for period in ("All", day[:7]):
                by_scope[(country, period)][merchant].add(amount)
        if area == "INT" and day in edge_dates:
            edge_dates[day][merchant].add(amount)
        if ident == "15923":
            united_receipt = (merchant, day, amount)
        if area == "INT" and day[:7] == "2018-04" and row["CATEGORY"] == "AIRLINES":
            april_airlines[ident] = amount
    if united_receipt != ("UNITED AIRLINES", "2017-09-29", Decimal("13000.00")):
        raise ValueError("The United receipt lookup differs for transaction 15923")
    if april_airlines != {"30675": Decimal("802.76"), "31742": Decimal("223.05")}:
        raise ValueError("The April international airline postings differ from the desktop selection")

    summary, ranking = {}, {}
    for key, merchants in by_scope.items():
        order = sorted(merchants, key=lambda name: (-merchants[name].net, name))[:5]
        scope_net = sum(spend.net for spend in merchants.values())
        leaders_net = sum(merchants[name].net for name in order)
        summary[key] = {
            "Postings": sum(spend.count for spend in merchants.values()), "Merchants": len(merchants),
            "ScopeNetUSD": scope_net, "TopFiveUSD": leaders_net, "TopFivePct": percent(leaders_net, scope_net),
            "TopFivePostings": sum(merchants[name].count for name in order),
        }
        for name in order:
            spend = merchants[name]
            ranking[(*key, name)] = {"Postings": spend.count, "NetUSD": spend.net,
                                     "ScopePct": percent(spend.net, scope_net)}

    check_groups("Merchant_scope.csv", ["Scope", "Period"], summary)
    check_groups("Merchant_top5.csv", ["Scope", "Period", "Merchant"], ranking)
    for key, expected in {
        ("All", "All"): ("714241.14", "10.39", 4193, 49008),
        ("INT", "All"): ("51531.62", "20.61", 23, 1217),
        ("INT", "2018-04"): ("3491.53", "83.36", 5, 21),
    }.items():
        row = summary[key]
        if (row["TopFiveUSD"], row["TopFivePct"], row["TopFivePostings"], row["Postings"]) != (
                Decimal(expected[0]), Decimal(expected[1]), expected[2], expected[3]):
            raise ValueError(f"The merchant narrative differs from source data at {key}")
    # Compare real single-day selections and a date beyond the source range, preserving DAX blanks.
    with (HERE / "Evidence" / "Merchant_edge_checks.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if sorted(row["PostingDate"] for row in rows) != sorted(edge_dates):
        raise ValueError("Missing or repeated merchant edge-case dates")
    for row in rows:
        merchants = edge_dates[row["PostingDate"]]
        values = sorted((x.net for x in merchants.values()), reverse=True)
        net = sum(values, Decimal(0))
        leader_net = sum(values[:5], Decimal(0))
        expected = (len(values) or None, net if values else None, leader_net if values else None,
                    percent(leader_net, net) if net > 0 else None, Decimal(100) if net > 0 else None)
        columns = ("Merchants", "ScopeUSD", "TopFiveUSD", "TopFivePct", "RowSharePct")
        actual = tuple(Decimal(row[k]) if row[k] else None for k in columns)
        flags = (row["TopShareBlank"].lower(), row["RowShareBlank"].lower())
        if actual != expected or flags != (str(net <= 0).lower(),) * 2:
            raise ValueError(f"Unexpected net or share for {row['PostingDate']}")
    print(f"PASS Merchant_edge_checks.csv: {len(rows)} single-day scopes, including an empty slice")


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
            "ShareOfNetDeclinePct": percent(april - june, decline), "JuneMinusAprilUSD": june - april,
            "AprilPostings": signed.get(("2018-04", category), {}).get("all", Spend()).count,
            "JunePostings": signed.get(("2018-06", category), {}).get("all", Spend()).count,
        }
    check_groups("Category_Bridge.csv", ["Category"], bridge)
    if sum(row["AprilMinusJuneUSD"] for row in bridge.values()) != decline:
        raise ValueError("Category bridge does not explain the full company decline")
    movements = {key: row["JuneMinusAprilUSD"] for key, row in bridge.items()}
    falls = [n for n in movements.values() if n < 0]
    rises = [n for n in movements.values() if n > 0]
    gross, offsets = -sum(falls), sum(rises)
    top3 = -sum(sorted(falls)[:3])
    largest = sorted(movements, key=lambda k: -abs(movements[k]))[:5]
    other_keys = movements.keys() - set(largest)
    other = sum(movements[k] for k in other_keys)
    if (gross - offsets != decline or len(bridge) != 155 or len(falls) != 82 or len(rises) != 73
            or set(k[0] for k in largest) != set(SHORT_LABELS)):
        raise ValueError("Gross changes or the waterfall category breakdown differ from the visual")
    check_groups("Movement_Totals.csv", ["Scope"], {("Both countries",): {
        "AprilNetUSD": months["2018-04"].net, "JuneNetUSD": months["2018-06"].net,
        "JuneMinusAprilUSD": -decline, "ActiveCategories": len(bridge), "FallingCategories": len(falls),
        "GrossDecreasesUSD": -gross, "RisingCategories": len(rises), "OffsettingIncreasesUSD": offsets,
        "OffsetPctOfGrossFalls": percent(offsets, gross), "Top3DeclinesUSD": top3,
        "Top3PctOfNetFall": percent(top3, decline), "Top3PctOfGrossFalls": percent(top3, gross),
        "Other150NetChangeUSD": other,
    }})
    for month, expected_posts, expected_net in [("2018-04", 2044, Decimal("244563.47")),
                                               ("2018-06", 1714, Decimal("221512.11"))]:
        groups = [signed.get((month, k[0]), {}).get("all", Spend()) for k in other_keys]
        if (sum(s.count for s in groups), sum(s.net for s in groups)) != (expected_posts, expected_net):
            raise ValueError(f"Other 150 drill selection disagrees in {month}")
    highest = max(movements, key=movements.get)
    if (SHORT_LABELS[highest[0]], movements[highest], bridge[highest]["ShareOfNetDeclinePct"]) != (
            "Hearing aids", Decimal("7446.07"), Decimal("-5.08")):
        raise ValueError("The reverse-sort example differs from the published analysis")
    airline_gross_delta = flow[("2018-04", "AIRLINES")]["ChargesUSD"] - flow[("2018-06", "AIRLINES")]["ChargesUSD"]
    if percent(airline_gross_delta, -movements[("AIRLINES",)]) != Decimal("87.06"):
        raise ValueError("Recheck the positive-charge component of the airline decrease")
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


def check_page(page, template, expected_types, expected_us, headings):
    for key in ("name", "ordinal", "width", "height", "displayOption"):
        if page[key] != template[key]:
            raise ValueError(f"The template geometry or page identity differs at {key}")
    if json.loads(page["filters"] or "[]"):
        raise ValueError("A P7 page has an unexpected saved filter")
    original = template["visualContainers"][0]
    original_cfg = json.loads(original["config"])
    boxes = [(box, json.loads(box["config"])) for box in page["visualContainers"]]
    right = [(box, cfg) for box, cfg in boxes if cfg["name"] == original_cfg["name"]]
    if len(right) != 1:
        raise ValueError("The official right-hand analysis textbox is missing or duplicated")
    right_box, right_cfg = right[0]
    right_text = extract_textbox_text(right_cfg["singleVisual"])
    if any(h not in right_text for h in headings):
        raise ValueError("The analysis textbox is missing a discovery")
    # Replace only the paragraphs before comparing the native shell and saved geometry.
    path = right_cfg["singleVisual"]["objects"]["general"][0]["properties"]
    path["paragraphs"] = original_cfg["singleVisual"]["objects"]["general"][0]["properties"]["paragraphs"]
    if right_cfg != original_cfg or {k: v for k, v in right_box.items() if k != "config"} != {
            k: v for k, v in original.items() if k != "config"}:
        raise ValueError("The official right-hand textbox shell differs")
    left = [(box, cfg["singleVisual"]) for box, cfg in boxes if box is not right_box]
    if Counter(vis["visualType"] for _, vis in left) != expected_types:
        raise ValueError("Unexpected native visual types or counts")
    us_only = 0
    words = count_english_words(right_text)
    for i, (box, vis) in enumerate(left):
        x, y, w, h = (box[k] for k in ("x", "y", "width", "height"))
        if min(x, y) < 0 or min(w, h) <= 0 or x + w > right_box["x"] or y + h > page["height"]:
            raise ValueError("A visual exceeds the left area or canvas")
        for other, _ in left[:i]:
            if (x < other["x"] + other["width"] and other["x"] < x + w and
                    y < other["y"] + other["height"] and other["y"] < y + h):
                raise ValueError("Two left-hand visuals overlap")
        for item in json.loads(box.get("filters") or "[]"):
            if item["expression"].get("Column", {}).get("Property") == "COUNTRY":
                values = item["filter"]["Where"][0]["Condition"]["In"]["Values"]
                if values != [[{"Literal": {"Value": "'USA'"}}]]:
                    raise ValueError("Unexpected visual country filter")
                us_only += 1
        if vis["visualType"] == "textbox":
            words += count_english_words(extract_textbox_text(vis))
    if us_only != expected_us:
        raise ValueError("Unexpected number of USA-specific visuals")
    controls = sum(vis["visualType"] in ("slicer", "actionButton") for _, vis in left)
    chart_count = sum(vis["visualType"] not in ("textbox", "slicer", "actionButton") for _, vis in left)
    print(f"PASS {page['displayName']}: {chart_count} data visuals, controls={controls}, "
          f"{count_english_words(right_text)} right-hand and {words} total textbox words")
    return words


def check_interactions(page, allowed, signatures):
    """Identify data visuals by type and first field, then check all directed pairs."""
    ids = {}
    for box in page["visualContainers"]:
        cfg = json.loads(box["config"])
        vis = cfg["singleVisual"]
        if vis["visualType"] in ("textbox", "actionButton"):
            continue
        fields = [f["queryRef"] for group in vis["projections"].values() for f in group]
        key = (vis["visualType"], fields[0], fields[1] if vis["visualType"] == "clusteredBarChart" else None)
        if key not in signatures:
            raise ValueError(f"Unrecognised visual {key}")
        ids[cfg["name"]] = signatures[key]
        if vis["visualType"] == "waterfallChart":
            breakdown = vis["objects"]["breakdown"][0]["properties"]["maxBreakdowns"]["expr"]["Literal"]["Value"]
            if (breakdown != "5L" or vis["projections"]["Breakdown"][0]["queryRef"] != "TRANSACTIONS.P7 category label"
                    or vis["projections"]["Y"][0]["queryRef"] != "TRANSACTIONS.Scattersumamount"):
                raise ValueError("Waterfall bindings or five-step breakdown differ")
        role = ids[cfg["name"]]
        if role in {"country_filter", "date_filter"}:
            mode = vis["objects"]["data"][0]["properties"]["mode"]["expr"]["Literal"]["Value"]
            if mode != {"country_filter": "'Dropdown'", "date_filter": "'Between'"}[role]:
                raise ValueError("The country or posting-date slicer changed mode")
        if role == "merchants" and fields != ["TRANSACTIONS." + field for field in (
                "MERCHANT", "ScatterNumberTransactions", "Scattersumamount", "P7 Merchant share of scope")]:
            raise ValueError("Merchant ranking does not expose counts, net spend and share")
        if role == "trail" and fields != ["TRANSACTIONS." + field for field in (
                "TRANSACTION NUMBER (T#)", "DATE", "MERCHANT", "Scattersumamount")]:
            raise ValueError("The receipt lookup lacks its identifier, date, merchant or signed amount")
        if role == "states" and fields[1:] != ["P7.USPostsShare", "P7.USNetShare"]:
            raise ValueError("State comparison must display both fixed US shares")
        if role == "ledger" and (len(fields) != 7 or fields[3:5] != [
                "TRANSACTIONS.P7 Change USD", "TRANSACTIONS.P7 Share of net fall"]):
            raise ValueError("Movement ledger needs its seven comparison fields")
        if ids[cfg["name"]] == "donut" and vis["projections"]["Y"][0]["queryRef"] != "TRANSACTIONS.Scattersumamount":
            raise ValueError("Country segments must represent net spend")
    relations = json.loads(page["config"])["relationships"]
    if any(x["type"] != 3 for x in relations):
        raise ValueError("Unrecognised explicit interaction override")
    blocked = {(ids[x["source"]], ids[x["target"]]) for x in relations}
    pairs = {(a, b) for a in ids.values() for b in ids.values() if a != b}
    if pairs - blocked != allowed or len(blocked) != len(relations):
        raise ValueError("The page's saved interaction paths differ from the tested paths")


def check_navigation(source, destination):
    buttons = []
    for box in source["visualContainers"]:
        visual = json.loads(box["config"])["singleVisual"]
        if visual["visualType"] == "actionButton":
            props = visual["vcObjects"]["visualLink"][0]["properties"]
            buttons.append(tuple(props[k]["expr"]["Literal"]["Value"] for k in (
                "show", "type", "navigationSection")))
    if buttons != [("true", "'PageNavigation'", "'" + destination["name"] + "'")]:
        raise ValueError(f"Broken page navigation on {source['displayName']}")


def check_report(raw, desktop_facts):
    audit = json.loads((HERE / "Evidence" / "P7_Model_Audit.json").read_text(encoding="utf-8"))
    values = facts_fingerprint(raw)
    if values != audit["m1_facts"] or values != audit["reopened_facts"]:
        raise ValueError("Original transactions differ from the reopened model evidence")
    if desktop_facts and facts_fingerprint(desktop_facts.read_bytes(), check_label=True) != values:
        raise ValueError("The freshly supplied Desktop transaction export differs from M1")
    pbix = HERE / "v1_P7.pbix"
    with zipfile.ZipFile(pbix) as archive:
        if (hashlib.sha256(pbix.read_bytes()).hexdigest() != audit["candidate_sha256"] or
                hashlib.sha256(archive.read("DataModel")).hexdigest() != audit["candidate_model_sha256"]):
            raise ValueError("Candidate differs from the audited Power BI binary")
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le"))
    with zipfile.ZipFile(ROOT / "Assignment_3" / "Group Project Assignment 3 - POWER BI FILE.pbix") as starter:
        official = json.loads(starter.read("Report/Layout").decode("utf-16-le"))["sections"]
    pages = layout["sections"]
    if (len(pages) != 8 or pages[:6] != official[:6] or
            [p["displayName"] for p in pages[-2:]] != ["Problem 7 Dashboard 1", "Problem 7 Dashboard 2"]):
        raise ValueError("Expected the six official P1–P6 pages and the two P7 tabs")
    if json.loads(layout["config"])["activeSectionIndex"] != 6:
        raise ValueError("The file must open on the P7 overview")
    if any(p.get("parameters") or p.get("boundSection") == pages[7]["name"] for p in layout.get("pods", [])):
        raise ValueError("Check for an old drill-through route to the spending drivers")
    a, b = pages[-2:]
    check_navigation(a, b)
    check_navigation(b, a)
    first = check_page(a, official[6], {"tableEx": 5, "clusteredBarChart": 1, "lineChart": 1,
                                       "donutChart": 1, "card": 3, "slicer": 2, "actionButton": 1, "textbox": 1}, 2,
                       ["Which merchants merit a review?", "How sensitive is concentration?",
                        "Where should controls be sampled?"])
    second = check_page(b, official[7], {"tableEx": 2, "waterfallChart": 1, "card": 3,
                                        "actionButton": 1, "textbox": 1}, 0,
                        ["How the fall reconciles", "What the ranking measures", "Airline charges and credits"])
    if first + second > 600:
        raise ValueError("The two P7 pages together exceed 600 textbox words")
    tx = "TRANSACTIONS."
    month = "LocalDateTable_e03ca898-628b-4ae4-a338-1def64fff02c.Month"
    details = {"share", "five", "scope", "merchants", "trail", "profile", "trend"}
    countries = {"donut", "countries"}
    allowed = {(c, t) for c in ("country_filter", "date_filter") for t in details | countries}
    allowed.update((c, t) for c in countries for t in details)
    allowed.update({("merchants", "trail"), ("profile", "trail"), ("states", "cities")})
    check_interactions(a, allowed, {
        ("slicer", tx + "COUNTRY", None): "country_filter", ("slicer", tx + "DATE", None): "date_filter",
        ("card", tx + "P7 Top five merchant share", None): "share",
        ("card", tx + "P7 Top five merchant net USD", None): "five",
        ("card", tx + "Scattersumamount", None): "scope",
        ("tableEx", tx + "MERCHANT", None): "merchants",
        ("tableEx", tx + "TRANSACTION NUMBER (T#)", None): "trail",
        ("donutChart", tx + "COUNTRY", None): "donut", ("tableEx", tx + "COUNTRY", None): "countries",
        ("tableEx", tx + "CATEGORY", None): "profile", ("lineChart", month, None): "trend",
        ("clusteredBarChart", tx + "STATE", "P7.USPostsShare"): "states", ("tableEx", tx + "STATE", None): "cities",
    })
    check_interactions(b, {("waterfall", "postings"), ("ledger", "postings")}, {
        ("waterfallChart", month, None): "waterfall", ("tableEx", tx + "CATEGORY", None): "ledger",
        ("tableEx", month, None): "postings", ("card", tx + "P7 Gross decreases USD", None): "decreases",
        ("card", tx + "P7 Offsetting increases USD", None): "offsets", ("card", tx + "P7 Change USD", None): "net",
    })
    print(f"PASS official textbox shells, interaction paths and {first + second} combined words "
          f"across both P7 pages. PASS {values['rows']} original facts and {values['source_fields']} fields.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", nargs="?", type=Path, help="Optional local copy of M1's fixed CSV")
    parser.add_argument("--m2-workbook", type=Path, help="Also check both countries and all 21 months in M2’s fixed workbook (openpyxl)")
    parser.add_argument("--desktop-facts", type=Path, help="Optional fresh Desktop export of the 11 source fields plus P7 category label")
    args = parser.parse_args()
    raw = args.csv_file.read_bytes() if args.csv_file else subprocess.check_output(
        ["git", "-C", str(ROOT), "show", f"{M1}:{CSV_PATH}"]
    )
    reconcile(raw)
    reconcile_seminar(raw, args.m2_workbook)
    reconcile_merchants(raw)
    check_report(raw, args.desktop_facts)
