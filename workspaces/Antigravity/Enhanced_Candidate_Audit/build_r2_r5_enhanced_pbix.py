#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build verified R2 (Button UX Repair) and R5 (Baseline-Safe Critical Thinking Pages) PBIX copies.

Strictly preserves the compiled DataModel byte-for-byte and NEVER modifies Moodle source files.
Produces three isolated copies inside workspaces/Antigravity/Enhanced_Candidate_Audit/:
  1. GroupNo_dataanalytics_R2_ButtonsFixed.pbix
       - Repairs all 12 actionButtons across Pages 0-4 & 6-9 (Ctrl+click tooltips,
         hover/selected/disabled states, outline borders, visualHeader=false) and adds
         a native Back button on Review queue. Zero changes to any baseline data visual.
  2. GroupNo_dataanalytics_R5_BaselineSafe_Innovations.pbix
       - 100% BYTE-FOR-BYTE IDENTICAL Pages 0-9 (zero modifications to any existing
         page, visual, or measure) + 2 brand-new native Critical Thinking pages:
         Page 10 ('Tax & cutoff audit') and Page 11 ('FY19 pace & vendor').
  3. GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix
       - Combines R2 button repairs (including Page 5 nav parity & Page 8 Back button)
         with R5 Pages 10-11, keeping all official Problem 1-7 data visuals, queries,
         filters, sorts, and P6/P7 narratives 100% intact.
"""

from __future__ import annotations

import copy
import csv
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

WORK_DIR = Path(r"d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit")
SOURCE_PBIX = WORK_DIR / "GroupNo_dataanalytics_Enhanced_Candidate.pbix"
TRANSACTIONS_CSV = WORK_DIR / "_ref_TRANSACTIONS_full.csv"
EXPECTED_SOURCE_SHA = "2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76"

PAGES_DIR = "Report/definition/pages/"
P5_ID = "ReportSection"  # Problem 6 Analysis
P6_ID = "ReportSectionfc0ac0182030085537c9"  # Problem 7 Dashboard 1
P8_ID = "ReportSectionce71d85d36734170bedd"  # Review queue
P10_ID = "ReportSectiona1b2c3d4e5f600000010"  # NEW: Tax & cutoff audit
P11_ID = "ReportSectiona1b2c3d4e5f600000011"  # NEW: FY19 pace & vendor

NAVY = "#193C50"
INK = "#203B49"
TEAL = "#11696A"
TEAL_TXT = "#12685E"
MINT = "#E2F0EC"
MINT_HOVER = "#C7E4DC"
MINT_PRESS = "#AED8CC"
AMBER = "#FFF1D5"
AMBER_HOVER = "#FDE0A8"
AMBER_PRESS = "#F7CD7A"
AMBER_BORDER = "#D4A359"
GOLD = "#784B12"
GOLD_DARK = "#4A2D08"
RUST = "#9F4428"
PALE = "#EDF2F5"
WHITE = "#FFFFFF"
DISABLED_BG = "#EDF2F5"
DISABLED_TXT = "#8A99A4"
DISABLED_BORDER = "#D0DBE2"


def L(val: str) -> dict:
    return {"expr": {"Literal": {"Value": val}}}


def S(text: str) -> dict:
    return L("'" + text.replace("'", "''") + "'")


def solid(hex_color: str) -> dict:
    return {"solid": {"color": S(hex_color)}}


def serial(obj: dict) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def vid(seed: str) -> str:
    return hashlib.sha1(seed.encode("utf-8")).hexdigest()[:20]


def col_expr(entity: str, prop: str, src: str | None = None) -> dict:
    sref = {"Source": src} if src else {"Entity": entity}
    return {"Column": {"Expression": {"SourceRef": sref}, "Property": prop}}


def msr_expr(entity: str, prop: str, src: str | None = None) -> dict:
    sref = {"Source": src} if src else {"Entity": entity}
    return {"Measure": {"Expression": {"SourceRef": sref}, "Property": prop}}


def agg_sum_expr(entity: str, prop: str) -> dict:
    return {"Aggregation": {"Expression": col_expr(entity, prop), "Function": 0}}


def col_proj(entity: str, prop: str, display: str | None = None, active: bool = False) -> dict:
    d = {"field": col_expr(entity, prop), "queryRef": f"{entity}.{prop}"}
    if display:
        d["displayName"] = display
    if active:
        d["active"] = True
    return d


def msr_proj(entity: str, prop: str, display: str | None = None) -> dict:
    d = {"field": msr_expr(entity, prop), "queryRef": f"{entity}.{prop}"}
    if display:
        d["displayName"] = display
    return d


def sum_proj(entity: str, prop: str, display: str) -> dict:
    return {
        "field": agg_sum_expr(entity, prop),
        "queryRef": f"Sum({entity}.{prop})",
        "displayName": display,
    }


def make_adv_filter(
    seed: str,
    entity: str,
    field_expr: dict,
    where_cond: dict,
) -> dict:
    return {
        "name": vid(seed),
        "field": field_expr,
        "type": "Advanced",
        "filter": {
            "Version": 2,
            "From": [{"Name": "t", "Entity": entity, "Type": 0}],
            "Where": [{"Condition": where_cond}],
        },
        "howCreated": "User",
    }


def make_cat_filter(seed: str, entity: str, prop: str, values: list[str]) -> dict:
    return {
        "name": vid(seed),
        "field": col_expr(entity, prop),
        "type": "Categorical",
        "filter": {
            "Version": 2,
            "From": [{"Name": "t", "Entity": entity, "Type": 0}],
            "Where": [
                {
                    "Condition": {
                        "In": {
                            "Expressions": [col_expr(entity, prop, src="t")],
                            "Values": [[{"Literal": {"Value": v}}] for v in values],
                        }
                    }
                }
            ],
        },
        "howCreated": "User",
    }


def load_amazon_literals() -> list[str]:
    names = set()
    with TRANSACTIONS_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            m = r["MERCHANT"].strip()
            u = m.upper()
            if "AMAZON" in u or "AMZN" in u:
                names.add(m)
    return ["'" + m.replace("'", "''") + "'" for m in sorted(names)]


def cmp_cond(kind: int, left: dict, right_lit: str) -> dict:
    # kind: 0 ==, 1 >, 2 >=, 3 <, 4 <=
    return {"Comparison": {"ComparisonKind": kind, "Left": left, "Right": {"Literal": {"Value": right_lit}}}}


def upgrade_action_button(
    btn: dict,
    *,
    label: str | None = None,
    warm: bool | None = None,
    mode: str | None = None,
    target_page_id: str | None = None,
    tooltip_body: str | None = None,
) -> dict:
    """Repair an actionButton visual in-place: Ctrl+click tooltip, 4 states, border, no visualHeader."""
    vis = btn["visual"]
    objs = vis.setdefault("objects", {})
    vc = vis.setdefault("visualContainerObjects", {})

    # Determine current warm vs teal theme if not explicitly passed
    cur_text = ""
    cur_fill = ""
    for item in objs.get("text", []):
        p = item.get("properties", {})
        if "text" in p:
            cur_text = p["text"]["expr"]["Literal"]["Value"].strip("'")
    for item in objs.get("fill", []):
        p = item.get("properties", {})
        if "fillColor" in p:
            cur_fill = p["fillColor"]["solid"]["color"]["expr"]["Literal"]["Value"].strip("'").upper()

    if label is None:
        # Clean double-space typos like "Spending drivers  →"
        label = " ".join(cur_text.split())
    if warm is None:
        warm = (cur_fill == AMBER)

    vlink_list = vc.setdefault("visualLink", [{"properties": {}}])
    vl_props = vlink_list[0].setdefault("properties", {})
    if mode is None:
        mode = vl_props.get("type", {}).get("expr", {}).get("Literal", {}).get("Value", "'PageNavigation'").strip("'")

    # Build clean Ctrl+click tooltip
    if tooltip_body is None:
        existing_tip = vl_props.get("tooltip", {}).get("expr", {}).get("Literal", {}).get("Value", "''").strip("'")
        tooltip_body = existing_tip
    if not tooltip_body.lower().startswith("ctrl+click"):
        full_tip = f"Ctrl+click in Desktop (click in Reading View) — {tooltip_body}"
    else:
        full_tip = tooltip_body

    # Rebuild visualLink cleanly
    new_vl = {
        "show": L("true"),
        "type": S(mode),
        "tooltip": S(full_tip),
    }
    if mode == "PageNavigation":
        dest = target_page_id or vl_props["navigationSection"]["expr"]["Literal"]["Value"].strip("'")
        new_vl["navigationSection"] = S(dest)
    elif mode == "Drillthrough":
        dest = target_page_id or vl_props["drillthroughSection"]["expr"]["Literal"]["Value"].strip("'")
        new_vl["drillthroughSection"] = S(dest)
        new_vl["enabledTooltip"] = S(
            "Ctrl+click in Desktop (click in Reading View) to drill into the selected transaction's case evidence."
        )
        new_vl["disabledTooltip"] = S(
            "First click one transaction row in the queue table below, then Ctrl+click here to open its evidence."
        )
    elif mode == "Back":
        pass

    vc["visualLink"] = [{"properties": new_vl}]

    # Disable visualHeader on tiny buttons so ? / ... never collides with hover/click
    vc["visualHeader"] = [{"properties": {"show": L("false")}}]
    vc.pop("visualHeaderTooltip", None)
    vc["general"] = [{"properties": {"altText": S(full_tip)}}]

    # Configure 4 interactive visual states (default, hover, selected, disabled) + subtle outline
    bg_def = AMBER if warm else MINT
    bg_hov = AMBER_HOVER if warm else MINT_HOVER
    bg_sel = AMBER_PRESS if warm else MINT_PRESS
    txt_def = GOLD if warm else TEAL_TXT
    txt_hov = GOLD_DARK if warm else NAVY
    bdr_def = AMBER_BORDER if warm else "#8CC5BA"
    bdr_hov = GOLD if warm else TEAL

    objs["icon"] = [{"properties": {"show": L("false")}}]
    objs["outline"] = [
        {"properties": {"show": L("true")}},
        {
            "properties": {"lineColor": solid(bdr_def), "weight": L("1D")},
            "selector": {"id": "default"},
        },
        {
            "properties": {"lineColor": solid(bdr_hov), "weight": L("1.5D")},
            "selector": {"id": "hover"},
        },
        {
            "properties": {"lineColor": solid(bdr_hov), "weight": L("1.5D")},
            "selector": {"id": "selected"},
        },
        {
            "properties": {"lineColor": solid(DISABLED_BORDER), "weight": L("1D")},
            "selector": {"id": "disabled"},
        },
    ]
    objs["fill"] = [
        {"properties": {"show": L("true")}},
        {
            "properties": {"fillColor": solid(bg_def), "transparency": L("0D")},
            "selector": {"id": "default"},
        },
        {
            "properties": {"fillColor": solid(bg_hov), "transparency": L("0D")},
            "selector": {"id": "hover"},
        },
        {
            "properties": {"fillColor": solid(bg_sel), "transparency": L("0D")},
            "selector": {"id": "selected"},
        },
        {
            "properties": {"fillColor": solid(DISABLED_BG), "transparency": L("0D")},
            "selector": {"id": "disabled"},
        },
    ]
    objs["text"] = [
        {"properties": {"show": L("true")}},
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(txt_def),
                "fontSize": L("9.5D"),
                "fontFamily": S("Arial"),
                "horizontalAlignment": S("center"),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "default"},
        },
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(txt_hov),
                "fontSize": L("9.5D"),
                "fontFamily": S("Arial"),
                "bold": L("true"),
                "horizontalAlignment": S("center"),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "hover"},
        },
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(txt_hov),
                "fontSize": L("9.5D"),
                "fontFamily": S("Arial"),
                "bold": L("true"),
                "horizontalAlignment": S("center"),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "selected"},
        },
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(DISABLED_TXT),
                "fontSize": L("9.5D"),
                "fontFamily": S("Arial"),
                "horizontalAlignment": S("center"),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "disabled"},
        },
    ]
    return btn


def clone_visual(template: dict, seed: str, x: float, y: float, w: float, h: float) -> dict:
    d = copy.deepcopy(template)
    d["name"] = vid(seed)
    d["position"] = {"x": x, "y": y, "z": 0, "width": w, "height": h, "tabOrder": 0}
    d.pop("filterConfig", None)
    return d


def set_header_textbox(tb: dict, heading: str, subtitle: str) -> dict:
    tb["visual"]["objects"] = {
        "general": [
            {
                "properties": {
                    "paragraphs": [
                        {
                            "textRuns": [
                                {
                                    "value": heading,
                                    "textStyle": {"fontFamily": "Arial", "fontSize": "18pt", "color": NAVY, "fontWeight": "bold"},
                                },
                                {
                                    "value": "    " + subtitle,
                                    "textStyle": {"fontFamily": "Arial", "fontSize": "9.5pt", "color": INK},
                                },
                            ]
                        }
                    ]
                }
            }
        ]
    }
    vc = tb["visual"].setdefault("visualContainerObjects", {})
    vc["visualHeader"] = [{"properties": {"show": L("false")}}]
    vc.pop("visualHeaderTooltip", None)
    return tb


def configure_card(
    card: dict,
    title: str,
    proj: dict,
    bg_hex: str,
    fg_hex: str,
    precision: int = 2,
    filters: list[dict] | None = None,
    help_text: str | None = None,
) -> dict:
    v = card["visual"]
    v["query"] = {"queryState": {"Values": {"projections": [proj]}}}
    v["objects"] = {
        "labels": [
            {
                "properties": {
                    "color": solid(fg_hex),
                    "fontFamily": S("Arial"),
                    "fontSize": L("20D"),
                    "bold": L("true"),
                    "labelDisplayUnits": L("1D"),
                    "labelPrecision": L(f"{precision}L"),
                }
            }
        ],
        "categoryLabels": [{"properties": {"show": L("false")}}],
    }
    vc = v.setdefault("visualContainerObjects", {})
    vc["title"] = [
        {
            "properties": {
                "show": L("true"),
                "text": S(title),
                "fontColor": solid(fg_hex),
                "background": solid(bg_hex),
                "alignment": S("center"),
                "fontSize": L("10D"),
                "fontFamily": S("Arial"),
                "bold": L("true"),
            }
        }
    ]
    vc["background"] = [{"properties": {"show": L("true"), "color": solid(bg_hex), "transparency": L("0D")}}]
    vc["border"] = [{"properties": {"show": L("true"), "color": solid("#DCE4EA"), "radius": L("4D")}}]
    if help_text:
        vc["visualHeader"] = [{"properties": {"show": L("true"), "showTooltipButton": L("true"), "showOptionsMenu": L("false")}}]
        vc["visualHeaderTooltip"] = [
            {
                "properties": {
                    "type": S("Default"),
                    "text": S(help_text),
                    "titleFontColor": solid(INK),
                    "background": solid(WHITE),
                    "fontFamily": S("Arial"),
                    "fontSize": L("10D"),
                }
            }
        ]
    if filters:
        card["filterConfig"] = {"filters": filters}
    return card


def configure_bar(
    bar: dict,
    title: str,
    cat_projection: dict,
    val_projection: dict,
    bar_hex: str,
    sort_field: dict,
    sort_dir: str = "Descending",
    title_bg: str = MINT,
    title_fg: str = INK,
    show_labels: bool = True,
    filters: list[dict] | None = None,
    help_text: str | None = None,
) -> dict:
    v = bar["visual"]
    v["query"] = {
        "queryState": {
            "Category": {"projections": [dict(cat_projection, active=True)]},
            "Y": {"projections": [val_projection]},
        },
        "sortDefinition": {"sort": [{"field": sort_field, "direction": sort_dir}]},
    }
    v["objects"] = {
        "dataPoint": [{"properties": {"fill": solid(bar_hex)}}],
        "labels": [
            {
                "properties": {
                    "show": L("true" if show_labels else "false"),
                    "fontSize": L("8.5D"),
                    "fontFamily": S("Arial"),
                    "color": solid(INK),
                }
            }
        ],
        "categoryAxis": [{"properties": {"fontSize": L("8.5D"), "fontFamily": S("Arial"), "showAxisTitle": L("false")}}],
        "valueAxis": [{"properties": {"fontSize": L("8D"), "fontFamily": S("Arial"), "showAxisTitle": L("false")}}],
        "legend": [{"properties": {"show": L("false")}}],
    }
    vc = v.setdefault("visualContainerObjects", {})
    vc["title"] = [
        {
            "properties": {
                "show": L("true"),
                "text": S(title),
                "fontColor": solid(title_fg),
                "background": solid(title_bg),
                "fontSize": L("10D"),
                "fontFamily": S("Arial"),
                "bold": L("true"),
            }
        }
    ]
    vc["border"] = [{"properties": {"show": L("true"), "color": solid("#DCE4EA"), "radius": L("4D")}}]
    if help_text:
        vc["visualHeader"] = [{"properties": {"show": L("true"), "showTooltipButton": L("true"), "showOptionsMenu": L("true")}}]
        vc["visualHeaderTooltip"] = [
            {
                "properties": {
                    "type": S("Default"),
                    "text": S(help_text),
                    "titleFontColor": solid(INK),
                    "background": solid(WHITE),
                    "fontFamily": S("Arial"),
                    "fontSize": L("10D"),
                }
            }
        ]
    if filters:
        bar["filterConfig"] = {"filters": filters}
    return bar


def configure_table(
    tbl: dict,
    title: str,
    projections: list[dict],
    col_widths: list[int],
    sort_field: dict,
    sort_dir: str = "Descending",
    show_totals: bool = True,
    title_bg: str = PALE,
    title_fg: str = INK,
    filters: list[dict] | None = None,
    help_text: str | None = None,
) -> dict:
    v = tbl["visual"]
    v["query"] = {
        "queryState": {"Values": {"projections": projections}},
        "sortDefinition": {"sort": [{"field": sort_field, "direction": sort_dir}]},
    }
    objs = v.setdefault("objects", {})
    objs["total"] = [{"properties": {"totals": L("true" if show_totals else "false")}}]
    objs["columnWidth"] = [
        {"properties": {"value": L(f"{w}D")}, "selector": {"metadata": p["queryRef"]}}
        for p, w in zip(projections, col_widths, strict=True)
    ]
    vc = v.setdefault("visualContainerObjects", {})
    vc["title"] = [
        {
            "properties": {
                "show": L("true"),
                "text": S(title),
                "fontColor": solid(title_fg),
                "background": solid(title_bg),
                "fontSize": L("10D"),
                "fontFamily": S("Arial"),
                "bold": L("true"),
            }
        }
    ]
    vc["border"] = [{"properties": {"show": L("true"), "color": solid("#DCE4EA"), "radius": L("4D")}}]
    if help_text:
        vc["visualHeader"] = [{"properties": {"show": L("true"), "showTooltipButton": L("true"), "showOptionsMenu": L("true")}}]
        vc["visualHeaderTooltip"] = [
            {
                "properties": {
                    "type": S("Default"),
                    "text": S(help_text),
                    "titleFontColor": solid(INK),
                    "background": solid(WHITE),
                    "fontFamily": S("Arial"),
                    "fontSize": L("10D"),
                }
            }
        ]
    if filters:
        tbl["filterConfig"] = {"filters": filters}
    return tbl


def build_new_innovation_pages(templates: dict) -> dict[str, tuple[dict, dict[str, dict]]]:
    """Construct Page 10 (Tax & Cutoff Audit) and Page 11 (FY19 Pace & Vendor Radar)."""
    new_pages: dict[str, tuple[dict, dict[str, dict]]] = {}

    # ==================== PAGE 10: Tax & cutoff audit ====================
    p10_page = copy.deepcopy(templates["page"])
    p10_page["name"] = P10_ID
    p10_page["displayName"] = "Tax & cutoff audit"
    p10_page.pop("pageBinding", None)
    p10_page.pop("filterConfig", None)
    p10_page.pop("visibility", None)
    p10_page["visualInteractions"] = []
    p10_vs: dict[str, dict] = {}

    # Header & Nav buttons
    h10 = set_header_textbox(
        clone_visual(templates["title"], "p10-title", 12, 5, 760, 35),
        "Tax & cutoff audit",
        "Unused TAX column ($30.3k)  ·  Non-profit tax check  ·  FY17/18 cutoff lag",
    )
    p10_vs[h10["name"]] = h10

    b10_back = upgrade_action_button(
        clone_visual(templates["button"], "p10-back", 784, 7, 96, 28),
        label="← Back",
        warm=False,
        mode="Back",
        tooltip_body="Return to your previous page.",
    )
    p10_vs[b10_back["name"]] = b10_back

    b10_q = upgrade_action_button(
        clone_visual(templates["button"], "p10-queue", 890, 7, 146, 28),
        label="Review queue →",
        warm=True,
        mode="PageNavigation",
        target_page_id=P8_ID,
        tooltip_body="Open the transaction review queue.",
    )
    p10_vs[b10_q["name"]] = b10_q

    b10_p11 = upgrade_action_button(
        clone_visual(templates["button"], "p10-p11", 1046, 7, 222, 28),
        label="FY19 pace & vendor →",
        warm=False,
        mode="PageNavigation",
        target_page_id=P11_ID,
        tooltip_body="Open FY18/19 cap-breach radar, Amazon 506-name consolidation, and same-day split batches.",
    )
    p10_vs[b10_p11["name"]] = b10_p11

    # Filters
    f_tax_pos = make_adv_filter(
        "p10-f-tax-pos",
        "TRANSACTIONS",
        col_expr("TRANSACTIONS", "TAX"),
        cmp_cond(1, col_expr("TRANSACTIONS", "TAX", src="t"), "0D"),
    )
    f_state_il = make_cat_filter("p10-f-il", "TRANSACTIONS", "STATE", ["'IL'"])
    f_cutoff_mon = make_adv_filter(
        "p10-f-mon0702",
        "TRANSACTIONS",
        col_expr("TRANSACTIONS", "DATE"),
        cmp_cond(0, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-07-02T00:00:00'"),
    )
    f_cutoff_win = make_adv_filter(
        "p10-f-cutoff-win",
        "TRANSACTIONS",
        col_expr("TRANSACTIONS", "DATE"),
        {
            "And": {
                "Left": cmp_cond(2, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-06-28T00:00:00'"),
                "Right": cmp_cond(4, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-07-03T00:00:00'"),
            }
        },
    )
    f_tax_gt100 = make_adv_filter(
        "p10-f-tax-gt100",
        "TRANSACTIONS",
        col_expr("TRANSACTIONS", "TAX"),
        cmp_cond(1, col_expr("TRANSACTIONS", "TAX", src="t"), "100D"),
    )

    # Row 1 KPI Cards (y=48, h=86)
    c10_1 = configure_card(
        clone_visual(templates["card"], "p10-c1", 12, 48, 298, 86),
        "Total tax paid (USD)",
        sum_proj("TRANSACTIONS", "TAX", "Total tax paid (USD)"),
        NAVY,
        WHITE,
        precision=2,
        help_text="Full-period sum of TRANSACTIONS[TAX] ($30,284.84). Previously unused column across all 10 baseline pages.",
    )
    c10_2 = configure_card(
        clone_visual(templates["card"], "p10-c2", 322, 48, 298, 86),
        "Tax-charged postings (TAX > 0)",
        msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Taxed postings"),
        PALE,
        INK,
        precision=0,
        filters=[f_tax_pos],
        help_text="7,636 postings carried positive sales/service tax; verify non-profit exemption certificates.",
    )
    c10_3 = configure_card(
        clone_visual(templates["card"], "p10-c3", 632, 48, 306, 86),
        "Illinois (HQ state) tax USD",
        sum_proj("TRANSACTIONS", "TAX", "Illinois tax USD"),
        AMBER,
        GOLD,
        precision=2,
        filters=[f_state_il],
        help_text="Illinois accounts for $18,176.09 (60.0%) of total tax paid across 5,142 postings.",
    )
    c10_4 = configure_card(
        clone_visual(templates["card"], "p10-c4", 950, 48, 318, 86),
        "FY cutoff Mon 2018-07-02 USD",
        msr_proj("TRANSACTIONS", "Scattersumamount", "Mon 2018-07-02 USD"),
        MINT,
        TEAL_TXT,
        precision=2,
        filters=[f_cutoff_mon],
        help_text="June 30, 2018 was Saturday (0 bank postings). Weekend swipes batch-posted Monday July 2 ($23,446.38 across 149 postings), crossing into FY18/19.",
    )
    for c in (c10_1, c10_2, c10_3, c10_4):
        p10_vs[c["name"]] = c

    # Row 2 Charts (y=146, h=246)
    ch10_st = configure_bar(
        clone_visual(templates["bar"], "p10-bar-state", 12, 146, 396, 246),
        "Tax paid by state (USD) · IL & AZ lead",
        col_proj("TRANSACTIONS", "STATE", "State"),
        sum_proj("TRANSACTIONS", "TAX", "Tax USD"),
        TEAL,
        agg_sum_expr("TRANSACTIONS", "TAX"),
        "Descending",
        title_bg=MINT,
        filters=[copy.deepcopy(f_tax_pos)],
        help_text="IL ($18.2k) reflects HQ volume; AZ ($7.5k on $16.0k spend = 47.0% effective tax) flags Republic Services data anomalies.",
    )
    ch10_cat = configure_bar(
        clone_visual(templates["bar"], "p10-bar-cat", 420, 146, 432, 246),
        "Tax paid by category (USD) · Utilities 49% rate",
        col_proj("TRANSACTIONS", "CATEGORY", "Category"),
        sum_proj("TRANSACTIONS", "TAX", "Tax USD"),
        RUST,
        agg_sum_expr("TRANSACTIONS", "TAX"),
        "Descending",
        title_bg=AMBER,
        title_fg=GOLD,
        filters=[copy.deepcopy(f_tax_pos)],
        help_text="Utilities account for $7,469.36 of tax on just 48 postings (48.95% average tax rate), indicating bank Level-2 tax-field anomalies.",
    )
    ch10_cut = configure_bar(
        clone_visual(templates["bar"], "p10-bar-cutoff", 864, 146, 404, 246),
        "FY17/18 cutoff (Jun 28–Jul 3, 2018 · Sat/Sun = 0)",
        col_proj("TRANSACTIONS", "DATE", "Posting date"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "Net USD"),
        NAVY,
        col_expr("TRANSACTIONS", "DATE"),
        "Ascending",
        title_bg=PALE,
        filters=[f_cutoff_win],
        help_text="0 postings occur on Saturday/Sunday across the entire dataset. June 30, 2018 was Saturday; $23,446.38 spilled into Monday July 2, 2018 (FY18/19).",
    )
    for ch in (ch10_st, ch10_cat, ch10_cut):
        p10_vs[ch["name"]] = ch

    # Row 3 Table (y=404, w=1256, h=304)
    t10_cols = [
        col_proj("TRANSACTIONS", "TRANSACTION NUMBER (T#)", "Txn ID"),
        col_proj("TRANSACTIONS", "DATE", "Posted"),
        col_proj("TRANSACTIONS", "EMPID", "Emp"),
        col_proj("TRANSACTIONS", "MERCHANT", "Merchant"),
        col_proj("TRANSACTIONS", "STATE", "State"),
        col_proj("TRANSACTIONS", "CATEGORY", "Category"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "Pre-tax USD"),
        sum_proj("TRANSACTIONS", "TAX", "Tax USD"),
    ]
    t10 = configure_table(
        clone_visual(templates["table"], "p10-tbl-tax", 12, 404, 1256, 304),
        "Extreme tax audit (TAX > $100 · 54 postings · check >100% Republic Services AZ & 100% TAX=AMOUNT rows)",
        t10_cols,
        [74, 92, 58, 250, 56, 380, 124, 114],
        agg_sum_expr("TRANSACTIONS", "TAX"),
        "Descending",
        show_totals=True,
        title_bg=AMBER,
        title_fg=GOLD,
        filters=[f_tax_gt100],
        help_text="54 postings have TAX > $100 ($11,415.37 total). Includes 5 Republic Services (AZ) rows where TAX exceeds AMOUNT (133%-292%) and TAX=AMOUNT (100%) feed errors. Inspect original statements before concluding overpayment.",
    )
    p10_vs[t10["name"]] = t10
    new_pages[P10_ID] = (p10_page, p10_vs)

    # ==================== PAGE 11: FY19 pace & vendor ====================
    p11_page = copy.deepcopy(templates["page"])
    p11_page["name"] = P11_ID
    p11_page["displayName"] = "FY19 pace & vendor"
    p11_page.pop("pageBinding", None)
    p11_page.pop("filterConfig", None)
    p11_page.pop("visibility", None)
    p11_page["visualInteractions"] = []
    p11_vs: dict[str, dict] = {}

    h11 = set_header_textbox(
        clone_visual(templates["title"], "p11-title", 12, 5, 760, 35),
        "FY19 pace & vendor radar",
        "5M run-rate cap alerts (Jul–Nov 2018)  ·  506 Amazon names  ·  Same-day split batches",
    )
    p11_vs[h11["name"]] = h11

    b11_back = upgrade_action_button(
        clone_visual(templates["button"], "p11-back", 784, 7, 96, 28),
        label="← Back",
        warm=False,
        mode="Back",
        tooltip_body="Return to your previous page.",
    )
    b11_p10 = upgrade_action_button(
        clone_visual(templates["button"], "p11-p10", 890, 7, 178, 28),
        label="← Tax & cutoff audit",
        warm=False,
        mode="PageNavigation",
        target_page_id=P10_ID,
        tooltip_body="Return to Tax & cutoff audit.",
    )
    b11_q = upgrade_action_button(
        clone_visual(templates["button"], "p11-queue", 1078, 7, 190, 28),
        label="Open review queue →",
        warm=True,
        mode="PageNavigation",
        target_page_id=P8_ID,
        tooltip_body="Open transaction screening and drillthrough queue.",
    )
    for b in (b11_back, b11_p10, b11_q):
        p11_vs[b["name"]] = b

    # Filters for Page 11
    f_fy19_dates = make_adv_filter(
        "p11-f-fy19",
        "TRANSACTIONS",
        col_expr("TRANSACTIONS", "DATE"),
        {
            "And": {
                "Left": cmp_cond(2, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-07-01T00:00:00'"),
                "Right": cmp_cond(4, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-11-30T00:00:00'"),
            }
        },
    )
    f_pace_50k = make_adv_filter(
        "p11-f-pace50k",
        "TRANSACTIONS",
        msr_expr("TRANSACTIONS", "Scattersumamount"),
        cmp_cond(2, msr_expr("TRANSACTIONS", "Scattersumamount", src="t"), "20833.33D"),
    )
    f_amazon = make_cat_filter("p11-f-amzn", "TRANSACTIONS", "MERCHANT", load_amazon_literals())
    f_amt_pos = make_adv_filter(
        "p11-f-amtpos",
        "TRANSACTIONS",
        col_expr("TRANSACTIONS", "AMOUNT"),
        cmp_cond(1, col_expr("TRANSACTIONS", "AMOUNT", src="t"), "0D"),
    )
    f_cnt_ge4 = make_adv_filter(
        "p11-f-cntge4",
        "TRANSACTIONS",
        msr_expr("TRANSACTIONS", "ScatterNumberTransactions"),
        cmp_cond(2, msr_expr("TRANSACTIONS", "ScatterNumberTransactions", src="t"), "4L"),
    )
    f_sum_gt2500 = make_adv_filter(
        "p11-f-sumgt2500",
        "TRANSACTIONS",
        msr_expr("TRANSACTIONS", "Scattersumamount"),
        cmp_cond(1, msr_expr("TRANSACTIONS", "Scattersumamount", src="t"), "2500D"),
    )

    # Row 1 KPI Cards (y=48, h=86)
    c11_1 = configure_card(
        clone_visual(templates["card"], "p11-c1", 12, 48, 298, 86),
        "FY18/19 5M YTD spend (USD)",
        msr_proj("TRANSACTIONS", "Scattersumamount", "FY18/19 YTD USD"),
        NAVY,
        WHITE,
        precision=2,
        filters=[copy.deepcopy(f_fy19_dates)],
        help_text="Partial fiscal year Jul 1–Nov 30, 2018 ($1,629,347.34 across 11,828 postings). Do not compare directly to full 12-month FY17/18 without annualization.",
    )
    c11_2 = configure_card(
        clone_visual(templates["card"], "p11-c2", 322, 48, 298, 86),
        "FY18/19 active cardholders",
        msr_proj("TRANSACTIONS", "Total Cardholders", "FY18/19 cardholders"),
        PALE,
        INK,
        precision=0,
        filters=[copy.deepcopy(f_fy19_dates)],
        help_text="334 active cardholders in Jul–Nov 2018; 8 are on pace to breach $50,000 (2 already over $50k in 5 months!).",
    )
    c11_3 = configure_card(
        clone_visual(templates["card"], "p11-c3", 632, 48, 306, 86),
        "Amazon family net (506 names)",
        msr_proj("TRANSACTIONS", "Scattersumamount", "Amazon family USD"),
        AMBER,
        GOLD,
        precision=2,
        filters=[copy.deepcopy(f_amazon)],
        help_text="Consolidating all 506 AMAZON/AMZN statement variants reveals $279,514.29 — overtaking United Airlines ($250,446.68) as NASDAX's true #1 vendor!",
    )
    c11_4 = configure_card(
        clone_visual(templates["card"], "p11-c4", 950, 48, 318, 86),
        "Amazon family postings",
        msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Amazon postings"),
        MINT,
        TEAL_TXT,
        precision=0,
        filters=[copy.deepcopy(f_amazon)],
        help_text="3,864 postings (7.88% of all company transactions) fragmented across 506 statement names — major enterprise business-account consolidation opportunity.",
    )
    for c in (c11_1, c11_2, c11_3, c11_4):
        p11_vs[c["name"]] = c

    # Row 2 Left: FY18/19 Cap-Breach Radar Bar Chart (exact 8 employees >= $20,833.33 in 5M!)
    ch11_pace = configure_bar(
        clone_visual(templates["bar"], "p11-bar-pace", 12, 146, 618, 262),
        "FY18/19 early-warning radar (5M YTD >= $20,833 = $50k/yr pace · 190 & 22 already >$50k)",
        col_proj("TRANSACTIONS", "EMPID", "Employee"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "5M YTD USD"),
        RUST,
        msr_expr("TRANSACTIONS", "Scattersumamount"),
        "Descending",
        title_bg=AMBER,
        title_fg=GOLD,
        show_labels=True,
        filters=[copy.deepcopy(f_fy19_dates), f_pace_50k],
        help_text="Proactive preventive control: linear 5-month pace threshold ($50,000 * 5/12 = $20,833.33) flags 8 cardholders (6 NEW vs FY17/18). EMP 190 ($80.6k) & EMP 22 ($69.2k, $0 in FY17/18) already breached $50k; EMP 195 ($49.3k) is $711 away. Subject to seasonality.",
    )
    p11_vs[ch11_pace["name"]] = ch11_pace

    # Row 2 Right: Amazon 506-Name Fragmentation Table
    t11_amzn_cols = [
        col_proj("TRANSACTIONS", "MERCHANT", "Amazon statement name"),
        msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Postings"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "Net USD"),
    ]
    t11_amzn = configure_table(
        clone_visual(templates["table"], "p11-tbl-amzn", 642, 146, 626, 262),
        "Amazon fragmentation audit (506 names · total $279,514 > United Airlines $250,447)",
        t11_amzn_cols,
        [360, 100, 130],
        msr_expr("TRANSACTIONS", "Scattersumamount"),
        "Descending",
        show_totals=True,
        title_bg=MINT,
        filters=[copy.deepcopy(f_amazon)],
        help_text="Every statement string containing AMAZON or AMZN (506 distinct strings, 0 false positives). Order-suffixed strings hide $53.8k beyond the top two names, making Amazon NASDAX's largest vendor.",
    )
    p11_vs[t11_amzn["name"]] = t11_amzn

    # Row 3: Same-Day Multi-Posting Split / Batch Exposure Table (>=4 postings & >$2,500 same day)
    t11_split_cols = [
        col_proj("TRANSACTIONS", "DATE", "Posted"),
        col_proj("TRANSACTIONS", "EMPID", "Employee"),
        col_proj("TRANSACTIONS", "MERCHANT", "Merchant"),
        msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Same-day postings"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "Same-day positive USD"),
    ]
    t11_split = configure_table(
        clone_visual(templates["table"], "p11-tbl-splits", 12, 420, 1256, 288),
        "Same-day multi-posting batch radar (>=4 positive postings & >$2,500 same day · 79 batches, $460.5k · exposes EMP 308 $73.9k & EMP 348 SAS)",
        t11_split_cols,
        [120, 100, 620, 175, 200],
        msr_expr("TRANSACTIONS", "Scattersumamount"),
        "Descending",
        show_totals=True,
        title_bg=PALE,
        filters=[f_amt_pos, f_cnt_ge4, f_sum_gt2500],
        help_text="Single-posting $2,500 rules miss same-day multi-posting batches. Top row: EMP 308 posted 51 consecutive $1,449.81 United Airlines charges ($73,940.31) on 2018-04-19 — explaining 75.9% of April 2018's airline spike. Also exposes EMP 348's 40 SAS charges on 2018-01-17 paired with 20 same-day refunds.",
    )
    p11_vs[t11_split["name"]] = t11_split

    new_pages[P11_ID] = (p11_page, p11_vs)
    return new_pages


def write_pbix(entries: dict[str, bytes], out_path: Path) -> str:
    with ZipFile(out_path, "w", ZIP_DEFLATED) as zout:
        for name, data in entries.items():
            zi = ZipInfo(name, (2026, 12, 9, 1, 0, 0))
            zi.compress_type = ZIP_DEFLATED
            zout.writestr(zi, data)
    return hashlib.sha256(out_path.read_bytes()).hexdigest()


def assign_z_and_serialize(entries: dict[str, bytes], pid: str, page: dict, visuals: dict[str, dict]) -> None:
    for idx, v in enumerate(sorted(visuals.values(), key=lambda x: (x["position"]["y"], x["position"]["x"]))):
        v["position"]["z"] = idx * 1000
        v["position"]["tabOrder"] = idx * 1000
    entries[f"{PAGES_DIR}{pid}/page.json"] = serial(page)
    for vid_key, v in visuals.items():
        entries[f"{PAGES_DIR}{pid}/visuals/{vid_key}/visual.json"] = serial(v)


def apply_r2_button_repairs(entries: dict[str, bytes], templates: dict, add_p5_button: bool = False) -> None:
    """Repair all existing actionButtons across Pages 0-9 + add Back button on Page 8 (Review queue)."""
    for name in list(entries.keys()):
        if name.startswith(PAGES_DIR) and name.endswith("/visual.json"):
            v = json.loads(entries[name].decode("utf-8-sig"))
            if v.get("visual", {}).get("visualType") == "actionButton":
                upgrade_action_button(v)
                entries[name] = serial(v)

    # On Page 8 (Review queue), narrow header title slightly (619 -> 512) and add native ← Back button at x=532
    p8_title_key = f"{PAGES_DIR}{P8_ID}/visuals/f307851d784230a752a5/visual.json"
    p8_title = json.loads(entries[p8_title_key].decode("utf-8-sig"))
    p8_title["position"]["width"] = 512
    entries[p8_title_key] = serial(p8_title)

    p8_back = upgrade_action_button(
        clone_visual(templates["button"], "p8-back-btn", 532, 7, 102, 28),
        label="← Back",
        warm=False,
        mode="Back",
        tooltip_body="Return to the page you came from (e.g. Problems 1-5 or Problem 7).",
    )
    p8_back["position"]["z"] = 1500
    p8_back["position"]["tabOrder"] = 1500
    entries[f"{PAGES_DIR}{P8_ID}/visuals/{p8_back['name']}/visual.json"] = serial(p8_back)

    # Optionally add matching Open review queue → button on Page 5 (Problem 6 Analysis) in Combined build
    if add_p5_button:
        # Place cleanly at top-right of Page 5 textbox margin (x=1092, y=10, w=176, h=28) after shifting textbox y=44, h=658
        p5_tb_key = f"{PAGES_DIR}{P5_ID}/visuals/00618c84b76bcb37bbdd/visual.json"
        p5_tb = json.loads(entries[p5_tb_key].decode("utf-8-sig"))
        p5_tb["position"]["y"] = 48
        p5_tb["position"]["height"] = 654
        entries[p5_tb_key] = serial(p5_tb)

        p5_btn = upgrade_action_button(
            clone_visual(templates["button"], "p5-queue-btn", 1092, 10, 176, 28),
            label="Open review queue →",
            warm=True,
            mode="PageNavigation",
            target_page_id=P8_ID,
            tooltip_body="Open transaction screening with an adjustable charge threshold and exportable case handoff.",
        )
        p5_btn["position"]["z"] = 2000
        p5_btn["position"]["tabOrder"] = 2000
        entries[f"{PAGES_DIR}{P5_ID}/visuals/{p5_btn['name']}/visual.json"] = serial(p5_btn)


def main() -> None:
    actual_sha = hashlib.sha256(SOURCE_PBIX.read_bytes()).hexdigest()
    assert actual_sha == EXPECTED_SOURCE_SHA, f"Source SHA mismatch: {actual_sha}"

    with ZipFile(SOURCE_PBIX) as zf:
        base_entries = {n: zf.read(n) for n in zf.namelist()}

    # Load clean visual templates from existing report
    templates = {
        "page": json.loads(base_entries[f"{PAGES_DIR}{P6_ID}/page.json"].decode("utf-8-sig")),
        "button": json.loads(base_entries[f"{PAGES_DIR}{P6_ID}/visuals/f12da10f9dfe568bf37e/visual.json"].decode("utf-8-sig")),
        "card": json.loads(base_entries[f"{PAGES_DIR}{P6_ID}/visuals/8fe262fd2ec15b63972e/visual.json"].decode("utf-8-sig")),
        "bar": json.loads(base_entries[f"{PAGES_DIR}{P6_ID}/visuals/f01b14fb7e8d5ea897c2/visual.json"].decode("utf-8-sig")),
        "table": json.loads(base_entries[f"{PAGES_DIR}{P6_ID}/visuals/036a51b3fe51844b9572/visual.json"].decode("utf-8-sig")),
        "title": json.loads(base_entries[f"{PAGES_DIR}{P6_ID}/visuals/34264be35e46044b1911/visual.json"].decode("utf-8-sig")),
    }

    # --- BUILD 1: R2 Button Fix ONLY ---
    r2_entries = dict(base_entries)
    apply_r2_button_repairs(r2_entries, templates, add_p5_button=False)
    out_r2 = WORK_DIR / "GroupNo_dataanalytics_R2_ButtonsFixed.pbix"
    sha_r2 = write_pbix(r2_entries, out_r2)
    print(f"[BUILD 1] {out_r2.name} | {out_r2.stat().st_size} bytes | SHA-256={sha_r2}")

    # --- BUILD 2: R5 Baseline-Safe Innovations ONLY (0 bytes changed on Pages 0-9!) ---
    r5_entries = dict(base_entries)
    new_pages = build_new_innovation_pages(templates)
    pages_meta = json.loads(r5_entries[f"{PAGES_DIR}pages.json"].decode("utf-8-sig"))
    pages_meta["pageOrder"].extend([P10_ID, P11_ID])
    r5_entries[f"{PAGES_DIR}pages.json"] = serial(pages_meta)
    for pid, (pg, vs) in new_pages.items():
        assign_z_and_serialize(r5_entries, pid, pg, vs)
    out_r5 = WORK_DIR / "GroupNo_dataanalytics_R5_BaselineSafe_Innovations.pbix"
    sha_r5 = write_pbix(r5_entries, out_r5)
    print(f"[BUILD 2] {out_r5.name} | {out_r5.stat().st_size} bytes | SHA-256={sha_r5}")

    # --- BUILD 3: Combined R2 Button Repairs + R5 Innovations ---
    comb_entries = dict(base_entries)
    apply_r2_button_repairs(comb_entries, templates, add_p5_button=True)
    new_pages_c = build_new_innovation_pages(templates)
    pages_meta_c = json.loads(comb_entries[f"{PAGES_DIR}pages.json"].decode("utf-8-sig"))
    pages_meta_c["pageOrder"].extend([P10_ID, P11_ID])
    comb_entries[f"{PAGES_DIR}pages.json"] = serial(pages_meta_c)
    for pid, (pg, vs) in new_pages_c.items():
        assign_z_and_serialize(comb_entries, pid, pg, vs)
    out_comb = WORK_DIR / "GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix"
    sha_comb = write_pbix(comb_entries, out_comb)
    print(f"[BUILD 3] {out_comb.name} | {out_comb.stat().st_size} bytes | SHA-256={sha_comb}")


if __name__ == "__main__":
    main()
