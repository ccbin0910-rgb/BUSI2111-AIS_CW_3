"""Build Member 6's native v2 report from the fixed, independently tested M8 candidate."""
import argparse
import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from io import BytesIO

ROLE = Path(__file__).resolve().parent
BASE_COMMIT = "ac8a36f508a2b4fbeba47791eb013cac273efca0"
BASE_PATH = "workspaces/R8_UAT/Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix"
BASE_SHA = "40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e"
PAGE_ROOT = "Report/definition/pages/"
PROC = "ReportSectionfc0ac0182030085537c9"
SPEND = "ReportSectionb4e3653376e3c5a40e23"
DATE_TABLE = "LocalDateTable_e03ca898-628b-4ae4-a338-1def64fff02c"
NAMES = ["UNITED RENTALS", "JAPAN AIR LINES", "EPIC DISPLAYS INC", "BRITISH A", "FLYSAFAIR DDQLIA-LHANN"]
NAVY, INK, TEAL, RUST = "#193C50", "#213C4C", "#11696A", "#92432E"
PALE, MINT, WARM, WHITE = "#EFF3F6", "#E4F2EF", "#F6EBE6", "#FFFFFF"
FONT = "Arial"

def literal(value):
    return {"expr": {"Literal": {"Value": value}}}

def quoted(value):
    return "'" + value.replace("'", "''") + "'"

def string(value):
    return literal(quoted(value))

def color(value):
    return {"solid": {"color": string(value)}}

def obj(visual, name):
    return visual["visual"]["objects"][name][0]["properties"]

def container(visual, name):
    return visual["visual"]["visualContainerObjects"][name][0]["properties"]

def move(visual, x, y, width, height, order):
    visual["position"].update(x=x, y=y, width=width, height=height, tabOrder=order)

def projections(visual):
    return visual["visual"]["query"]["queryState"]["Values"]["projections"]

def title(visual, text, bg=PALE, fg=INK, size=10, align="left"):
    container(visual, "title").update(text=string(text), background=color(bg), fontColor=color(fg),
                                      fontSize=literal(f"{size}D"), alignment=string(align))

def card(visual, text, bg, fg, size, precision=2):
    title(visual, text, bg, fg, 10, "center")
    container(visual, "background").update(color=color(bg))
    obj(visual, "labels").update(color=color(fg), fontSize=literal(f"{size}D"),
                                 labelPrecision=literal(f"{precision}L"))
    projections(visual)[0]["displayName"] = text

def field(entity, prop, kind="Column", alias=None):
    source = {"Entity": entity} if alias is None else {"Source": alias}
    return {kind: {"Expression": {"SourceRef": source}, "Property": prop}}

def projection(prop, label, kind="Column"):
    return {"field": field("TRANSACTIONS", prop, kind), "queryRef": f"TRANSACTIONS.{prop}", "displayName": label}

def has_values(prop, values):
    return {"In": {"Expressions": [field("TRANSACTIONS", prop, alias="t")],
                   "Values": [[{"Literal": {"Value": v}}] for v in values]}}

def native_filter(name, entity, prop, kind, condition):
    return {"name": name, "field": field(entity, prop), "type": kind,
            "filter": {"Version": 2, "From": [{"Name": "t", "Entity": entity, "Type": 0}],
                       "Where": [{"Condition": condition}]}, "howCreated": "User"}

def cohort_filters(april):
    def date_test(comparison, day):
        return {"Comparison": {"ComparisonKind": comparison, "Left": field(DATE_TABLE, "Date", alias="t"),
                               "Right": {"Literal": {"Value": f"datetime'2018-{day}T00:00:00'"}}}}
    tag = "a" if april else "b"
    interval = {"And" if april else "Or": {"Left": date_test(2 if april else 3, "04-01"),
                                           "Right": date_test(3 if april else 2, "05-01")}}
    return {"filters": [
        native_filter(tag+"1"*19, "TRANSACTIONS", "COUNTRY", "Categorical", has_values("COUNTRY", [quoted("INT")])),
        native_filter(tag+"2"*19, "TRANSACTIONS", "MERCHANT", "Categorical", has_values("MERCHANT", list(map(quoted,NAMES)))),
        native_filter(tag+"3"*19, DATE_TABLE, "Date", "Advanced", interval)]}

def table(visual, heading, widths, bg=PALE, aliases=None):
    title(visual, heading, bg)
    cols = projections(visual)
    if aliases:
        for col, alias in zip(cols, aliases, strict=True):
            col["displayName"] = alias
    visual["visual"]["objects"]["columnWidth"] = [
        {"properties": {"value": literal(f"{width}D")}, "selector": {"metadata": col["queryRef"]}}
        for col, width in zip(cols, widths, strict=True)]
    obj(visual, "columnHeaders").update(backColor=color("#F5F8F9"), fontColor=color(INK), fontSize=literal("9D"))
    obj(visual, "values").update(fontColorPrimary=color(INK), fontSize=literal("9D"))

def run(text, size=11, fg=INK, bold=False):
    style = {"fontFamily": FONT, "fontSize": f"{size}pt", "color": fg}
    if bold:
        style["fontWeight"] = "bold"
    return {"value": text, "textStyle": style}

def paragraphs(visual, lines):
    obj(visual, "general")["paragraphs"] = [{"textRuns": line} for line in lines]

def panel(visual, heading, subtitle, sections):
    lines = [[run(heading, 15, NAVY, True)], [run(subtitle, 9, TEAL, True)]]
    for label, body in sections:
        emphasis = r"(83\.36%|1\.30%|94\.35%|59\.34%|\$133,613\.19|259 days)"
        parts = re.split(emphasis, body)
        rich_body = [run(part, 10.5, TEAL if i % 2 else INK, bool(i % 2))
                     for i, part in enumerate(parts) if part]
        lines.extend([[run(" ", 6)], [run(label, 11, NAVY, True)], rich_body])
    paragraphs(visual, lines)

def add_visual(all_visuals, template, name, x, y, w, h, order):
    v = copy.deepcopy(template)
    v["name"] = name
    v["position"]["z"] = max(item["position"]["z"] for item in all_visuals.values()) + 1000
    move(v, x, y, w, h, order)
    all_visuals[name] = v
    return v

def isolate(page, sources, targets):
    interactions = page["visualInteractions"]
    existing = {(r["source"], r["target"]) for r in interactions}
    for src in sources:
        for dst in targets:
            if src != dst and (src, dst) not in existing:
                interactions.append({"source": src, "target": dst, "type": "NoFilter"})
                existing.add((src, dst))

def by_prefix(visuals, prefix):
    return next(v for k,v in visuals.items() if k.startswith(prefix))

def layout(visuals, specs):
    for index, (prefix, *box) in enumerate(specs):
        move(by_prefix(visuals, prefix), *box, index * 1000)

def button(visual):
    styles = visual["visual"]["objects"]
    for row in styles["fill"]:
        props = row["properties"]
        if "fillColor" in props:
            props["fillColor"] = color(MINT)
    for row in styles["text"]:
        props = row["properties"]
        if "fontColor" in props:
            props["fontColor"] = color(TEAL)


def procurement(page, visual):
    get = lambda prefix: by_prefix(visual, prefix)
    old = list(visual)
    layout(visual, [
        ("3426",10,0,786,40),("f12",805,5,173,27),("1e3",10,45,105,65),
        ("9d9",123,45,235,65),("8fe",366,45,161,65),("41c",535,45,148,65),
        ("be4",691,45,171,65),("f01",10,122,435,185),("036",455,122,523,185),
        ("568",10,319,165,151),("f35",185,319,458,151),("65f",653,319,325,151),
        ("996",10,482,248,221),("56f",268,482,420,221),("ce7",698,482,280,101)])
    paragraphs(get("3426"), [[run("Procurement concentration",17,NAVY,True),
                              run("     March 2017 – November 2018   ·   Net pre-tax USD",10)]])
    button(get("f12"))
    card(get("8fe"), "Top five share", NAVY, WHITE, 19)
    card(get("41c"), "Top five net USD", PALE, INK, 15)
    card(get("be4"), "Scope net USD", PALE, INK, 15)
    count_id, april_id, rest_id, group_id = [f"d710000000000000000{i}" for i in range(1,5)]
    count = add_visual(visual, get("8fe"), count_id, 870,45,108,65,6250)
    projections(count)[:] = [projection("ScatterNumberTransactions","Postings","Measure")]
    card(count,"Postings",PALE,INK,15,0)
    table(get("f01"), "Merchant ranking  ·  select a name", [171,61,104,79], MINT,
          ["Statement merchant","Posts","Net USD","Scope %"])
    table(get("036"), "Posting detail  ·  match an entry to its receipt", [64,89,212,112], MINT)
    title(get("568"), "Share of net spend", PALE)
    table(get("f35"), "Category mix  ·  net spend", [161,61,91,64,61])
    title(get("65f"), "Monthly net USD  ·  Jul 2017–Jun 2018")
    obj(get("65f"),"valueAxis")["labelDisplayUnits"] = literal("1D")
    title(get("996"), "US states  ·  full-period shares (%)")
    table(get("56f"), "US cities  ·  full-period US shares", [39,96,47,65,86,65])
    table(get("ce7"), "International and US profile", [39,62,72,80])
    group = add_visual(visual, get("3426"), group_id, 698,590,280,32,15500)
    paragraphs(group, [[run("April’s five · % of INT net spend",10,TEAL,True)]])
    for ident, x, label, april in [(april_id,698,"April 2018",True),(rest_id,842,"Other 20 months",False)]:
        cohort = add_visual(visual, get("8fe"), ident,x,624,136,78,16000 if april else 17000)
        projections(cohort)[:] = [projection("P7 Merchant share of scope", label, "Measure")]
        card(cohort,label,MINT if april else PALE,TEAL if april else INK,18)
        cohort["filterConfig"] = cohort_filters(april)
    # Only the rolling scope responds to the main controls; the fixed case compares identical names.
    live = {get(p)["name"] for p in ["1e3","9d9","568","ce7"]}
    isolate(page,[k for k in old if k not in live],[count_id])
    active = [k for k in old if visual[k]["visual"]["visualType"] not in {"textbox","actionButton"}]
    isolate(page, active + [count_id], [april_id,rest_id])
    isolate(page,[april_id,rest_id],active + [count_id,april_id,rest_id])
    panel(get("ea7"), "Dashboard analysis", "Full-period findings and fixed April comparison", [
        ("Which suppliers warrant review?",
         "The top five statement names account for $714,241 of $6.88m (10.39%). United Airlines leads at $250,447 across 548 postings. Select a merchant to inspect its entries. Two Amazon names appear separately. Check the supplier register before combining them."),
        ("Does April’s concentration persist?",
         "Select INT for international purchases. The full-period top-five share is 20.61%. April 2018 had 21 international postings. Five merchants had one each, together accounting for $3,491.53 of $4,188.69 in net spend (83.36%). The fixed cards track those same names. Only two recur in the other 20 months, together accounting for $3,189.09 of $245,795.79 (1.30%). Check the five April receipts before using that month to set contract priorities."),
        ("Where should controls be sampled?",
         "Illinois (IL) accounts for 51.84% of US postings and 38.24% of US net spend. Select the state to see its cities. Use posting volume to sample processing controls and net value to sample approvals.")])

def spending(page, visual, transaction_template):
    get = lambda prefix: by_prefix(visual, prefix)
    old = list(visual)
    layout(visual, [
        ("ba2",10,0,785,40),("231",805,5,173,27),("ddf",10,45,250,61),
        ("f40",270,45,222,61),("370",502,45,210,61),("110",10,116,968,172),
        ("9eb",10,297,968,168),("f68",10,475,968,106)])
    paragraphs(get("ba2"), [[run("Spending drivers",17,NAVY,True),
                             run("     April versus June 2018   ·   Net pre-tax USD",10)]])
    button(get("231"))
    card(get("ddf"),"Actual net change USD",NAVY,WHITE,19)
    card(get("f40"),"Gross decreases USD",WARM,RUST,16)
    card(get("370"),"Offsetting gains USD",MINT,TEAL,16)
    adjusted = add_visual(visual,get("ddf"),"d7200000000000000002",722,45,256,61,4500)
    card(adjusted,"Without two airline credits USD",PALE,INK,17)
    txn = "TRANSACTION NUMBER (T#)"
    exclusion = {"Not": {"Expression": has_values(txn, [quoted("36198"),quoted("36908")])}}
    adjusted["filterConfig"] = {"filters": [native_filter("e"+"1"*19, "TRANSACTIONS", txn, "Categorical", exclusion)]}
    title(get("110"),"April to June  ·  category contributions to the change",MINT)
    obj(get("110"),"labels").update(show=literal("true"), labelDisplayUnits=literal("1000D"), labelPrecision=literal("1L"))
    obj(get("110"),"valueAxis")["labelDisplayUnits"] = literal("1D")
    obj(get("110"),"valueAxis")["end"] = literal("460000D")
    table(get("9eb"),"Category ledger  ·  select a row for the posting breakdown", [264,114,114,126,104,85,85], MINT,
          ["Merchant category","April USD","June USD","Change USD","% of net fall","April posts","June posts"])
    table(get("f68"),"Posting breakdown  ·  positive charges and signed credits",[99,90,76,144,72,124,134,126])
    receipt = add_visual(visual, transaction_template,"d7200000000000000001",10,591,968,114,7500)
    cols = projections(receipt)
    cols[:] = [projection(p,label) for p,label in [
        ("TRANSACTION NUMBER (T#)","Txn ID"),("DATE","Posted"),("MERCHANT","Statement merchant"),
        ("EMPID","Employee ID"),("CITY","Merchant city"),("STATE","State")]] + [projection("Scattersumamount","Signed USD","Measure")]
    receipt["visual"]["query"]["sortDefinition"] = {"sort":[{"field":field("TRANSACTIONS","DATE"),"direction":"Ascending"}]}
    receipt["filterConfig"] = {"filters":[native_filter("c"+"1"*19,"TRANSACTIONS","AMOUNT","Categorical",
                                              has_values("AMOUNT",["13000D","-13000D"]))]}
    table(receipt,"Receipt check  ·  all-period postings of exactly +$13,000 or −$13,000",
          [92,139,216,111,141,70,123],MINT)
    obj(receipt,"total")["totals"] = literal("false")
    active = [k for k in old if visual[k]["visual"]["visualType"] not in {"textbox","actionButton"}]
    fixed = [receipt["name"], adjusted["name"]]
    isolate(page,active + fixed,fixed)
    isolate(page,fixed,active)
    panel(get("cfb"),"Dashboard analysis","Company-wide  ·  April versus June 2018",[
        ("How much of the fall is concentrated?",
         "Net spend fell $146,680.31 (35.98%). Airlines, hotels and restaurants account for $138,388.40. That is 94.35% of the net fall and 59.34% of all category decreases. Gains of $86,521.96 elsewhere explain the gap. Reverse the ledger sort to find those gains."),
        ("Would the fall survive a credit adjustment?",
         "Select Airlines. Positive charges fell from $97,415.42 to $9,526.13. Two June credits totalling $13,067.12 took airline net to −$3,540.99. The adjusted card excludes those two entries. Company spend would still fall $133,613.19 (32.78%). This comparison isolates posting effects. A saving requires evidence of what was purchased."),
        ("Can the $13,000 credit be matched?",
         "The full-period receipt check finds two United Airlines postings, 15923 and 36198, for employee 30. Both list Houston, Texas as the merchant location. They have opposite signs and are 259 days apart. Request the original ticket and refund advice before linking the entries.")])


def build(source, output):
    if hashlib.sha256(source).hexdigest() != BASE_SHA:
        raise ValueError("Expected the pinned M8 polished candidate. Check the input SHA-256.")
    replacements = {}
    def serialize(content):
        return (json.dumps(content, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    with ZipFile(BytesIO(source)) as donor:
        def read_page(id_):
            folder = PAGE_ROOT + id_ + "/"
            payload = json.loads(donor.read(folder + "page.json"))
            visuals = {p.split("/")[-2]: json.loads(donor.read(p)) for p in donor.namelist()
                       if p.startswith(folder + "visuals/") and p.endswith("/visual.json")}
            return folder, payload, visuals
        proc_dir, proc_page, proc_vis = read_page(PROC)
        spend_dir, spend_page, spend_vis = read_page(SPEND)
        transaction_template = copy.deepcopy(by_prefix(proc_vis, "036"))
        procurement(proc_page, proc_vis)
        spending(spend_page, spend_vis, transaction_template)
        for directory, page, visuals in [(proc_dir,proc_page,proc_vis),(spend_dir,spend_page,spend_vis)]:
            replacements[directory + "page.json"] = serialize(page)
            for identifier,v in visuals.items():
                replacements[f"{directory}visuals/{identifier}/visual.json"] = serialize(v)
        temp = output.with_suffix(".pbix.tmp")
        with ZipFile(temp, "w") as result:
            result.comment = donor.comment
            for entry in donor.infolist():
                body = replacements.pop(entry.filename, None)
                result.writestr(copy.copy(entry), donor.read(entry) if body is None else body)
            for name, body in sorted(replacements.items()):
                info = ZipInfo(name, (2026,12,7,0,0,0))
                info.compress_type = ZIP_DEFLATED
                result.writestr(info,body)
        temp.replace(output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="optional local copy of the pinned M8 PBIX")
    parser.add_argument("--output", type=Path, default=ROLE / "v2_P7.pbix")
    args = parser.parse_args()
    if args.source and args.source.resolve() == args.output.resolve():
        parser.error("Choose a different output path to keep the input intact.")
    source = (args.source.read_bytes() if args.source else
              subprocess.check_output(["git","show",f"{BASE_COMMIT}:{BASE_PATH}"], cwd=ROLE))
    build(source, args.output)
    print(f"{args.output.name}  {hashlib.sha256(args.output.read_bytes()).hexdigest()}")
