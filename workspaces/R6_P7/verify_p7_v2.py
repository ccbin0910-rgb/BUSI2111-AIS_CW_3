"""Verify the two P7 pages against the fixed, eight-page M8 polished candidate."""

import argparse
import csv
import hashlib
import io
import json
import math
import operator
import subprocess
import sys
import zipfile
from copy import deepcopy
from datetime import datetime, timedelta
from decimal import Decimal
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify_cw3_repo import count_english_words, extract_textbox_text

M8_COMMIT = "ac8a36f508a2b4fbeba47791eb013cac273efca0"
M8_PATH = "workspaces/R8_UAT/Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix"
M8_SHA256 = "40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e"
M6_EVIDENCE = "c8b2b85647db8580573b1b7789fba8396110f2eb:workspaces/R6_P7/Evidence/"
PAGES_DIR = "Report/definition/pages/"
OVERVIEW, MOVEMENT = "ReportSectionfc0ac0182030085537c9", "ReportSectionb4e3653376e3c5a40e23"
RIGHT_BOX = {OVERVIEW: "ea7cad33200d0d1b5b8d", MOVEMENT: "cfbc40f976a3ae12b6e6"}
COUNT, APRIL, OTHER, CAPTION = (f"d710000000000000000{i}" for i in range(1, 5))
RECEIPTS, COUNTERFACTUAL = "d7200000000000000001", "d7200000000000000002"
ADDITIONS = {OVERVIEW: {COUNT, APRIL, OTHER, CAPTION}, MOVEMENT: {RECEIPTS, COUNTERFACTUAL}}
COUNTRY_SLICER, DATE_SLICER = "1e3baddaa2b8f1c80cdb", "9d9c7b422d05fd789ab7"
SCOPE_NET = "be40284299c23cca9f70"
FACT = "TRANSACTIONS"
DATE_TABLE = "LocalDateTable_e03ca898-628b-4ae4-a338-1def64fff02c"
APRIL_NAMES = {"UNITED RENTALS", "JAPAN AIR LINES", "EPIC DISPLAYS INC", "BRITISH A", "FLYSAFAIR DDQLIA-LHANN"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def visual_path(page, name):
    return f"{PAGES_DIR}{page}/visuals/{name}/visual.json"


def visuals(z, page):
    prefix = f"{PAGES_DIR}{page}/visuals/"
    result = {}
    for path in z.namelist():
        if path.startswith(prefix) and path.endswith("/visual.json"):
            doc = json.loads(z.read(path))
            name = doc["name"]
            require(path == visual_path(page, name) and name not in result, f"Invalid visual ID/path: {path}")
            result[name] = doc
    return result


def semantic_query(visual):
    # In PBIR, the projection displayName is the visual's editable column heading.
    query = deepcopy(visual.get("query", {}))
    for state in query.get("queryState", {}).values():
        for projection in state.get("projections", []):
            projection.pop("displayName", None)
    return query


def analysis_shell(doc):
    shell = deepcopy(doc)
    shell["position"].pop("tabOrder", None)
    for entry in shell["visual"]["objects"]["general"]:
        entry["properties"].pop("paragraphs", None)
    return shell


def geometry(figures, page):
    boxes = {}
    tabs = set()
    right = RIGHT_BOX[page["name"]]
    edge = figures[right]["position"]["x"]
    for name, doc in figures.items():
        pos = doc["position"]
        x, y, w, h = (pos[k] for k in ("x", "y", "width", "height"))
        require(all(math.isfinite(v) for v in (x, y, w, h)) and min(x, y) >= 0 and min(w, h) > 0,
                f"Invalid bounds: {name}")
        limit = page["width"] if name == right else edge
        require(x + w <= limit + 0.01 and y + h <= page["height"] + 0.01, f"Outside its canvas column: {name}")
        boxes[name] = (x, y, x + w, y + h)
        tab = pos["tabOrder"]
        require(isinstance(tab, int) and tab >= 0 and tab not in tabs, f"Duplicate or invalid tab order: {name}")
        tabs.add(tab)
    for (a, (x1, y1, x2, y2)), (b, (u1, v1, u2, v2)) in combinations(boxes.items(), 2):
        overlap = min(x2, u2) - max(x1, u1), min(y2, v2) - max(y1, v1)
        require(min(overlap) <= 0.01, f"Overlapping visuals: {a} and {b}")


def edges(page, figures):
    result = {}
    for row in page.get("visualInteractions", []):
        a, b = row["source"], row["target"]
        require(a in figures and b in figures and a != b and (a, b) not in result, f"Invalid interaction {a} → {b}")
        result[a, b] = row["type"]
    return result


def interactions(page, ref_page, figures, original):
    old = edges(ref_page, original)
    actual = edges(page, figures)
    inherited = {pair: typ for pair, typ in actual.items() if all(name in original for name in pair)}
    require(inherited == old, "An original visual-to-visual interaction changed")
    selectable = {k for k, doc in original.items()
                  if doc["visual"]["visualType"] not in {"actionButton", "textbox", "card"}}
    if page["name"] == OVERVIEW:
        for fixed in (APRIL, OTHER):
            for source in selectable:
                require(actual.get((source, fixed)) == "NoFilter", f"Fixed cohort responds to {source}")
        for source in (COUNTRY_SLICER, DATE_SLICER):
            require(actual.get((source, COUNT), "DataFilter") == "DataFilter",
                    f"Sample-size card does not receive slicer {source}")
        for source in selectable:
            require(actual.get((source, COUNT), "DataFilter") == old.get((source, SCOPE_NET), "DataFilter"),
                    f"Posting count and scope net respond differently to {source}")
    else:
        for name in selectable:
            require(all(actual.get(pair) == "NoFilter" for pair in [(name, RECEIPTS), (RECEIPTS, name)]),
                    f"Fixed receipt evidence and {name} are not isolated")
        for name, fig in figures.items():
            if name != COUNTERFACTUAL and fig["visual"]["visualType"] not in {"textbox", "actionButton"}:
                require(actual.get((name, COUNTERFACTUAL)) == actual.get((COUNTERFACTUAL, name)) == "NoFilter",
                        f"Fixed company counterfactual and {name} are not isolated")


def model_field(expr, kind):
    col = expr[kind]
    return col["Expression"]["SourceRef"]["Entity"], col["Property"]


def require_card(doc, measure):
    vis = doc["visual"]
    require(vis["visualType"] == "card", f"{doc['name']} is not a native card")
    query = vis["query"]["queryState"]
    require(set(query) == {"Values"} and len(query["Values"]["projections"]) == 1,
            f"Unexpected card projections: {doc['name']}")
    projection = query["Values"]["projections"][0]
    require(model_field(projection["field"], "Measure") == (FACT, measure),
            f"Card {doc['name']} must evaluate {measure}")


def literal(expr, field):
    value = expr["Literal"]["Value"]
    if field == (DATE_TABLE, "Date"):
        require(value.startswith("datetime'") and value.endswith("'"), f"Unexpected PBIR date literal {value}")
        return datetime.fromisoformat(value[9:-1])
    if field == (FACT, "AMOUNT"):
        return Decimal(value.rstrip("DLMdml"))
    require(value.startswith("'") and value.endswith("'"), f"Unexpected PBIR text literal {value}")
    return value[1:-1].replace("''", "'")


def scalar_rule(node, field, aliases):
    """Compile a single-column PBIR predicate; reject unrecognised or cross-column expressions."""
    op, data = next(iter(node.items()))
    require(len(node) == 1, f"Ambiguous filter: {node}")
    if op in ("And", "Or"):
        left, x = scalar_rule(data["Left"], field, aliases)
        right, y = scalar_rule(data["Right"], field, aliases)
        combine = operator.and_ if op == "And" else operator.or_
        return lambda v: combine(left(v), right(v)), x | y
    if op == "Not":
        inner, values = scalar_rule(data["Expression"], field, aliases)
        return lambda v: not inner(v), values
    if op == "In":
        expressions = data["Expressions"]
        require(len(expressions) == 1 and all(len(row) == 1 for row in data["Values"]), "Expected a single field")
        expression = expressions[0]
        values = {literal(row[0], field) for row in data["Values"]}
        predicate = values.__contains__
    elif op == "Comparison":
        expression = data["Left"]
        value = literal(data["Right"], field)
        kind = data["ComparisonKind"]
        comparisons = {0: operator.eq, 1: operator.gt, 2: operator.ge, 3: operator.lt, 4: operator.le}
        require(kind in comparisons and (field == (DATE_TABLE, "Date") or kind == 0), "Unexpected filter operator")
        predicate, values = lambda v: comparisons[kind](v, value), {value}
    else:
        raise ValueError(f"Unsupported saved predicate {op}")
    column = expression["Column"]
    ref = column["Expression"]["SourceRef"]
    entity = ref.get("Entity", aliases.get(ref.get("Source")))
    require((entity, column["Property"]) == field, "Filter predicate targets another entity or field")
    return predicate, values


def rules(doc):
    by_field = {}
    for spec in doc.get("filterConfig", {}).get("filters", []):
        if "filter" not in spec:
            continue
        field = model_field(spec["field"], "Column")
        definition = spec["filter"]
        aliases = {item["Name"]: item["Entity"] for item in definition["From"]}
        for clause in definition["Where"]:
            by_field.setdefault(field, []).append(scalar_rule(clause["Condition"], field, aliases))
    return by_field


def expect_membership(compiled, members, outsider, *, exclude=False):
    mentioned = set(members) | {outsider}
    for _, values in compiled:
        mentioned.update(values)
    actual = {v for v in mentioned if all(test(v) for test, _ in compiled)}
    expected = mentioned - members if exclude else members
    require(actual == expected, f"Different saved filter members: expected {expected}, got {actual}")


def overview_additions(figures):
    require_card(figures[COUNT], "ScatterNumberTransactions")
    require(not rules(figures[COUNT]), "The slicer-driven posting count has a fixed predicate")
    caption = figures[CAPTION]["visual"]
    require(caption["visualType"] == "textbox" and extract_textbox_text(caption), "Missing fixed-cohort caption")
    for name in (APRIL, OTHER):
        doc = figures[name]
        require_card(doc, "P7 Merchant share of scope")
        filters = rules(doc)
        country, merchant, day = (FACT, "COUNTRY"), (FACT, "MERCHANT"), (DATE_TABLE, "Date")
        require(set(filters) == {country, merchant, day}, f"Unexpected comparison scope for {name}")
        expect_membership(filters[country], {"INT"}, "USA")
        expect_membership(filters[merchant], APRIL_NAMES, "__OTHER_STATEMENT_NAME__")
        first, last = datetime(2017, 3, 1), datetime(2018, 11, 30)
        for offset in range((last - first).days + 1):
            posted = first + timedelta(days=offset)
            in_april = posted.year == 2018 and posted.month == 4
            expected = in_april if name == APRIL else not in_april
            require(all(test(posted) for test, _ in filters[day]) == expected,
                    f"{name} has the wrong date scope on {posted}")


def receipt_table(doc):
    vis = doc["visual"]
    require(vis["visualType"] == "tableEx", "The cross-period evidence must be a native table")
    filters = rules(doc)
    amount = FACT, "AMOUNT"
    require(set(filters) == {amount}, "The all-period receipt evidence has an unexpected saved scope")
    expect_membership(filters[amount], {Decimal("-13000"), Decimal("13000")}, Decimal("0"))
    projected = []
    for projection in vis["query"]["queryState"]["Values"]["projections"]:
        field = projection["field"]
        if "Aggregation" in field:
            agg = field["Aggregation"]
            require(agg["Function"] == 0, "Expected sum for the signed receipt amount")
            field = agg["Expression"]
        kind = "Measure" if "Measure" in field else "Column"
        entity, prop = model_field(field, kind)
        require(entity == FACT, f"Unexpected receipt projection {entity}.{prop}")
        projected.append("AMOUNT" if (kind, prop) == ("Measure", "Scattersumamount") else prop)
    required = {"DATE", "TRANSACTION NUMBER (T#)", "EMPID", "MERCHANT", "AMOUNT"}
    require(required.issubset(projected) and len(set(projected)) == len(projected),
            "A required receipt field is missing or a projection is duplicated")


def company_counterfactual(doc):
    require_card(doc, "P7 Change USD")
    filters = rules(doc)
    id_field = FACT, "TRANSACTION NUMBER (T#)"
    require(set(filters) == {id_field}, "The company counterfactual must filter only transaction IDs")
    # Read the original role evidence, independently of wording or formatting in the v2 card.
    def evidence_csv(name):
        raw = subprocess.check_output(["git", "-C", str(ROOT), "show", M6_EVIDENCE + name])
        return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))

    credits = evidence_csv("June_Airline_Credits.csv")
    ids = {r["TransactionID"] for r in credits}
    require(len(credits) == 2 and ids == {"36198", "36908"}, "Unexpected original June airline credits")
    expect_membership(filters[id_field], ids, "15923", exclude=True)
    totals, = evidence_csv("Movement_Totals.csv")
    counterfactual = Decimal(totals["JuneMinusAprilUSD"]) - sum(Decimal(r["CreditsUSD"]) for r in credits)
    require(counterfactual == Decimal("-133613.19"), "Counterfactual disagrees with original posted amounts")
    print(f"PASS company change excluding postings 36198 and 36908: {counterfactual:,.2f} USD")


def check_page(before, after, name):
    prefix = f"{PAGES_DIR}{name}/"
    old_page, page = (json.loads(z.read(prefix + "page.json")) for z in (before, after))
    for key in ("name", "displayName", "displayOption", "width", "height", "pageBinding"):
        require(page.get(key) == old_page.get(key), f"{name}: changed {key}")
    require(not page.get("filterConfig", {}).get("filters"), f"{name}: page-level filter present")
    original, figures = (visuals(z, name) for z in (before, after))
    require(set(figures) == set(original) | ADDITIONS[name], f"{name}: unexpected visual inventory")
    for key, original_doc in original.items():
        doc, vis, old = figures[key], figures[key]["visual"], original_doc["visual"]
        require(vis["visualType"] == old["visualType"], f"{key}: native visual type changed")
        require(semantic_query(vis) == semantic_query(old), f"{key}: original fields, calculations or sort changed")
        require(doc.get("filterConfig") == original_doc.get("filterConfig"), f"{key}: original filters changed")
        require(vis.get("drillFilterOtherVisuals") == old.get("drillFilterOtherVisuals"), f"{key}: drill mode changed")
        behavior = {"slicer": ("data", "selection"), "waterfallChart": ("breakdown",)}
        for prop in behavior.get(vis["visualType"], ()):
            require(vis.get("objects", {}).get(prop) == old.get("objects", {}).get(prop),
                    f"{key}: changed {prop} behavior")
        if vis["visualType"] == "actionButton":
            link = vis["visualContainerObjects"]["visualLink"][0]["properties"]
            target = MOVEMENT if name == OVERVIEW else OVERVIEW
            for prop, value in {"show": "true", "type": "'PageNavigation'", "navigationSection": f"'{target}'"}.items():
                require(link[prop]["expr"]["Literal"]["Value"] == value, f"{name}: wrong navigation {prop}")
    official = RIGHT_BOX[name]
    require(analysis_shell(figures[official]) == analysis_shell(original[official]), f"{name}: right column changed")
    geometry(figures, page)
    interactions(page, old_page, figures, original)
    if name == OVERVIEW:
        overview_additions(figures)
    else:
        receipt_table(figures[RECEIPTS])
        company_counterfactual(figures[COUNTERFACTUAL])
    right = count_english_words(extract_textbox_text(figures[official]["visual"]))
    total = sum(count_english_words(extract_textbox_text(doc["visual"])) for doc in figures.values()
                if doc["visual"]["visualType"] == "textbox")
    require(right > 0, f"{name}: empty right-column analysis")
    print(f"PASS {page['displayName']}: {len(figures)} native visuals; {right} right-column words, {total} textbox words")
    return total


def verify(path):
    baseline = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{M8_COMMIT}:{M8_PATH}"])
    require(digest(baseline) == M8_SHA256, "M8 candidate differs from its recorded SHA-256")
    data = path.read_bytes()
    with zipfile.ZipFile(io.BytesIO(baseline)) as before, zipfile.ZipFile(io.BytesIO(data)) as after:
        require(after.testzip() is None, "Invalid candidate ZIP CRC")
        old, new = set(before.namelist()), set(after.namelist())
        require(len(new) == len(after.namelist()), "Duplicate ZIP member names")
        additions = {visual_path(page, name) for page, names in ADDITIONS.items() for name in names}
        require(new == old | additions, "ZIP inventory differs outside the expected new visual definitions")
        prefixes = tuple(f"{PAGES_DIR}{name}/" for name in ADDITIONS)
        protected = {p for p in old if not p.startswith(prefixes)}
        for member in protected:
            require(before.read(member) == after.read(member), f"Changed outside P7: {member}")
        meta = json.loads(after.read(PAGES_DIR + "pages.json"))
        order = meta["pageOrder"]
        require(len(order) == 8 and order[-2:] == [OVERVIEW, MOVEMENT] and meta["activePageName"] == order[0],
                "Expected eight original page IDs and Problem 1 as the startup page")
        total = sum(check_page(before, after, page) for page in (OVERVIEW, MOVEMENT))
        require(total <= 600, f"Combined Problem 7 text exceeds its 600-word limit: {total}")
        print(f"PASS {len(protected)} protected package members, including P1–P6, report metadata and DataModel")
        print(f"PASS signed receipt and cohort filter definitions, original interactions and {total}/600 P7 words")
        print(f"DataModel SHA-256 {digest(after.read('DataModel'))}")
    print(f"PBIX SHA-256 {digest(data)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbix", type=Path, default=HERE / "v2_P7.pbix")
    args = parser.parse_args()
    try:
        verify(args.pbix)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"FAIL: {exc}\n")
