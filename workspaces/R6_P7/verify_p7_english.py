"""Check the English labels, report interactions and category bridge in the M6 release."""
import argparse
import csv
import io
import json
import re
import subprocess
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

from verify_p7 import CSV_PATH, CSV_SHA, M1, SHORT_LABELS, facts_fingerprint
from verify_p7_v2 import (
    COUNTRY_SLICER, DATE_SLICER, HERE, MOVEMENT, OVERVIEW, PAGES_DIR, ROOT,
    digest, geometry, require, semantic_query, visuals,
)

V2_HASH = "6cc6be2f91cfee5c89ac43ab45a8fbef640dd131d5e669d030138a618f2cb7b6"
MODEL_HASH = "14e36aa6bd623013685efb6a7636d8161a18c531041857b37c1d7909d1c9cc87"
WATERFALL = "11017fbe02d5d20322c0"
STATES = "9965ad688e0f971925aa"
HAN = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0002fa1f]")


def setting(objects, name, prop):
    return objects[name][0]["properties"][prop]["expr"]["Literal"]["Value"]


def check_visual(old, doc):
    vis, prior = doc["visual"], old["visual"]
    name, kind = doc["name"], vis["visualType"]
    objects = vis.get("objects", {})
    require(kind == prior["visualType"], f"Visual type changed for {name}")
    require(old.get("filterConfig") == doc.get("filterConfig"), f"Filter changed for {name}")
    require(vis.get("drillFilterOtherVisuals") == prior.get("drillFilterOtherVisuals"), f"Drill changed for {name}")
    if name not in (COUNTRY_SLICER, DATE_SLICER):
        require(old["position"] == doc["position"], f"Visual moved: {name}")

    query, expected = semantic_query(vis), semantic_query(prior)
    if name == WATERFALL:
        tag = query["queryState"]["Breakdown"]["projections"][0]
        base = expected["queryState"]["Breakdown"]["projections"][0]
        require(tag["field"]["Column"]["Property"] == "P7 bridge category", "Missing bridge grouping")
        require(tag["queryRef"] == "TRANSACTIONS.P7 bridge category", "Wrong bridge field reference")
        tag["field"]["Column"]["Property"] = base["field"]["Column"]["Property"]
        tag["queryRef"] = base["queryRef"]
        require(setting(objects, "legend", "show") == "false", "Automatic language-dependent legend is active")
        require(setting(objects, "labels", "labelPrecision") == "2L", "Expected cents on waterfall labels")
        require(setting(objects, "labels", "labelDisplayUnits") == "1D", "Expected full USD labels")
        require(int(setting(objects, "breakdown", "maxBreakdowns")[:-1]) > 6, "Implicit Other bucket may return")
    require(query == expected, f"Query or sorting changed for {name}")
    if kind == "tableEx" and setting(objects, "total", "totals") == "true":
        require(setting(objects, "total", "label") == "'Total'", f"Table {name} uses an automatic total")
        return 1
    if name == COUNTRY_SLICER:
        require(setting(objects, "data", "mode") == "'HorizontalList'", "Country uses a localised dropdown")
        require(setting(objects, "selection", "selectAllCheckboxEnabled") == "false", "Localised All entry")
    if name == DATE_SLICER:
        require(setting(objects, "data", "mode") == "'Between'", "Date range changed")
    if name == STATES or kind == "scatterChart":
        require(setting(objects, "valueAxis", "labelDisplayUnits") == "1D", "Axis uses automatic units")
    if kind == "scatterChart":
        require(setting(vis["visualContainerObjects"], "title", "text") ==
                "'Transaction count and average spend by merchant category'", "Automatic P6 chart title")
        aliases = [vis["query"]["queryState"][role]["projections"][0]["displayName"] for role in ("X", "Y")]
        require(aliases == ["Transactions", "Average transaction (USD)"], "P6 axis labels differ")
    return 0


def check_report(path):
    base = HERE / "v2_P7.pbix"
    require(digest(base.read_bytes()) == V2_HASH, "Wrong fixed M6 v2 input")
    with ZipFile(base) as original, ZipFile(path) as current:
        require(current.testzip() is None, "PBIX contains a corrupt part")
        names = current.namelist()
        require(len(names) == len(set(names)), "Duplicate part names")
        old_query, = [n for n in original.namelist() if n.startswith("DAXQueries/") and n.endswith(".dax")]
        new_query = "DAXQueries/Measure%20catalog.dax"
        require(set(names) == (set(original.namelist()) - {old_query}) | {new_query}, "Unexpected package inventory")
        require(current.read(new_query) == original.read(old_query), "Saved DAX query body changed")
        tabs = json.loads(current.read("DAXQueries/.pbi/daxQueries.json").decode("utf-16le"))
        require(tabs["tabOrder"] == [tabs["defaultTab"]] == ["Measure catalog"], "Saved query name differs")

        enabled_totals = 0
        visual_count = 0
        for name in names:
            require(not HAN.search(unquote(name)), f"Chinese text in package path {name}")
            if name.startswith("Report/definition/") and name.endswith(".json"):
                doc = json.loads(current.read(name))
                require(not HAN.search(json.dumps(doc, ensure_ascii=False)), f"Chinese authored text in {name}")
            if name.endswith("/visual.json"):
                enabled_totals += check_visual(json.loads(original.read(name)), doc)
                visual_count += 1
            elif name not in {"DataModel", new_query, "DAXQueries/.pbi/daxQueries.json"}:
                require(current.read(name) == original.read(name), f"Shared package part changed: {name}")
        pages = json.loads(current.read(PAGES_DIR + "pages.json"))
        require(len(pages["pageOrder"]) == 8 and pages["pageOrder"][-2:] == [OVERVIEW, MOVEMENT], "Invalid page order")
        for page in (OVERVIEW, MOVEMENT):
            geometry(visuals(current, page), json.loads(current.read(PAGES_DIR + page + "/page.json")))
        require((visual_count, enabled_totals) == (47, 12), "Unexpected visual or visible total count")
        require(digest(current.read("DataModel")) == MODEL_HASH, "The tested model image changed")
    print("PASS 8 pages, 47 visuals, 12 English total labels, 2 P7 layouts, all filters and interactions")


def check_bridge(facts_file=None):
    raw = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{M1}:{CSV_PATH}"])
    require(digest(raw) == CSV_SHA, "M1 source differs")
    if facts_file:
        expected = facts_fingerprint(raw)
        require(facts_fingerprint(facts_file.read_bytes(), check_label=True) == expected, "Export differs from M1")
        print(f"PASS {expected['rows']} original transactions across {expected['source_fields']} fields and the original category labels")
    balances = defaultdict(lambda: [Decimal(0), Decimal(0)])
    raw_changes = defaultdict(Decimal)
    counts = defaultdict(lambda: [0, 0])
    categories = defaultdict(set)
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        month = row["DATE"][:7]
        if month not in ("2018-04", "2018-06"):
            continue
        key = SHORT_LABELS.get(row["CATEGORY"], "Other categories")
        index = int(month == "2018-06")
        amount = Decimal(row["AMOUNT"])
        balances[key][index] += amount
        raw_changes[row["CATEGORY"]] += amount if index else -amount
        counts[key][index] += 1
        categories[key].add(row["CATEGORY"])
    largest = sorted(raw_changes, key=lambda category: abs(raw_changes[category]), reverse=True)[:5]
    require(set(largest) == set(SHORT_LABELS), "Named categories are not the five largest absolute changes")
    with (HERE / "Evidence" / "P7_v3_Bridge.csv").open(encoding="utf-8-sig", newline="") as data:
        rows = list(csv.DictReader(data))
    require(len(rows) == 6 and {r["Bridge category"] for r in rows} == set(balances), "Six bridge groups required")
    for row in rows:
        key = row["Bridge category"]
        april, june = balances[key]
        actual = [Decimal(row[k]) for k in ("April net USD", "June net USD", "Change USD")]
        require(actual == [april, june, june - april], f"Difference in group {key}")
        require([int(row[k]) for k in ("April postings", "June postings")] == counts[key], f"Posting count in {key}")
        require(int(row["Source categories"]) == len(categories[key]), f"Source coverage in {key}")
    april = sum(v[0] for v in balances.values())
    june = sum(v[1] for v in balances.values())
    require((april, june, june - april) == tuple(map(Decimal, ["407623.65", "260943.34", "-146680.31"])), "Company bridge")
    require(len(categories["Other categories"]) == 150, "Residual category membership changed")
    print("PASS 155 source categories in 6 groups. April and June reconcile to the cent.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbix", type=Path, default=HERE / "v3_P7.pbix")
    parser.add_argument("--desktop-facts", type=Path, help="Optional export of the original source fields and P7 category label")
    args = parser.parse_args()
    check_report(args.pbix)
    check_bridge(args.desktop_facts)
