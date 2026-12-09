#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build GroupNo_dataanalytics_Executive_Portal_Candidate.pbix:
  - Adds Page 0: 'Home · Navigation' Executive Portal (activePageName) with live KPIs,
    3-column structured navigation to all 11 analytical pages, Ctrl+Click Desktop tip,
    and 4-color semantic governance legend.
  - Reorders trailing tabs cleanly while keeping Problems 1-7 exact syllabus sequence:
      Home · Navigation -> Problem 1..5 -> Problem 6 Analysis -> Problem 7 Dashboard 1..2
      -> Tax & cutoff audit -> FY19 pace & vendor -> Review queue -> Case evidence (hidden).
  - Adds consistent '← Home' navigation buttons on all 12 content pages + repairs all
    actionButtons (4 states, outline, Ctrl+Click tooltip, visualHeader=false, altText).
  - Applies baseline-safe R3 visual polish across all 13 pages:
      * Unified 4-color palette (#193C50 / #11696A / #9F4428 / #C88A2E) & neutral tints
      * Subtle 1px #DCE4EA rounded (4px) borders on cards/charts/tables/slicers
      * Soft #F8FAFC narrative sidebars on P6, P7 D1/D2, Review queue, Case evidence
      * Disables visualHeader clutter on headers & buttons while keeping data hover help
      * Problem 4: removes blank orphan Total rows on both tables
      * Problem 6: adds branded header bar, Home & Review queue buttons, framed scatter
      * Problem 7 D1: widens US cities (CITY 96->138px, zero truncation), raises Merchant
        ranking (165->198px for full Top 5), clarifies fixed INT card titles, preserves
        slider height >= 100px and all visualInteractions
      * Problem 7 D2: enables data labels on Charges and credits (USD) so negative credit
        bars are immediately readable
      * Explicit English 'Total' labels on new tables (prevents zh-CN locale '总计')
  - Keeps DataModel 100% byte-identical and all baseline Problem 1-7 queries, filters,
    sorts, and official narrative text 100% unchanged.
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
OUT_PBIX = WORK_DIR / "GroupNo_dataanalytics_Executive_Portal_Candidate.pbix"
TRANSACTIONS_CSV = WORK_DIR / "_ref_TRANSACTIONS_full.csv"
EXPECTED_SOURCE_SHA = "2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76"

PAGES_DIR = "Report/definition/pages/"

# Official baseline page IDs (verified from source pages.json)
P0_ID = "ReportSection318396ad0b4c5ab0601c"  # Problem 1
P1_ID = "ReportSection9f2f9ac016db2cc6dc54"  # Problem 2
P2_ID = "ReportSection51f316bc965552e94039"  # Problem 3
P3_ID = "a8ac3e1d117ee81d99db"              # Problem 4
P4_ID = "afcc67324b54f02c88ad"              # Problem 5
P5_ID = "ReportSection"                     # Problem 6 Analysis
P6_ID = "ReportSectionfc0ac0182030085537c9"  # Problem 7 Dashboard 1
P7_ID = "ReportSectionb4e3653376e3c5a40e23"  # Problem 7 Dashboard 2
P8_ID = "ReportSectionce71d85d36734170bedd"  # Review queue
P9_ID = "ReportSectioneb7d2a3f30584192b879"  # Case evidence (hidden drillthrough)

# New pages
P_HOME_ID = "ReportSectiona1b2c3d4e5f600000000"  # Home · Navigation
P10_ID = "ReportSectiona1b2c3d4e5f600000010"     # Tax & cutoff audit
P11_ID = "ReportSectiona1b2c3d4e5f600000011"     # FY19 pace & vendor

FINAL_PAGE_ORDER = [
    P_HOME_ID,
    P0_ID,
    P1_ID,
    P2_ID,
    P3_ID,
    P4_ID,
    P5_ID,
    P6_ID,
    P7_ID,
    P10_ID,
    P11_ID,
    P8_ID,
    P9_ID,
]

# Unified 4-color Executive Palette (R3 A1)
NAVY = "#193C50"
NAVY_DARK = "#0F2735"
INK = "#203B49"
MUTED = "#4A6170"
TEAL = "#11696A"
TEAL_TXT = "#12685E"
MINT = "#E2F0EC"
MINT_HOVER = "#C7E4DC"
MINT_PRESS = "#AED8CC"
MINT_BORDER = "#8CC5BA"
AMBER = "#FFF1D5"
AMBER_TINT = "#FCF8EE"
AMBER_HOVER = "#FDE0A8"
AMBER_PRESS = "#F7CD7A"
AMBER_BORDER = "#D4A359"
AMBER_SOFT_BDR = "#E6D4B3"
GOLD = "#784B12"
GOLD_DARK = "#4A2D08"
RUST = "#9F4428"
PALE = "#EDF2F5"
PALE_HOVER = "#DCE6EE"
PALE_PRESS = "#C9D8E4"
PALE_BORDER = "#94AAB9"
PANEL_BG = "#F7FAFC"
CARD_BORDER = "#DCE4EA"
WHITE = "#FFFFFF"
DISABLED_BG = "#EDF2F5"
DISABLED_TXT = "#8A99A4"
DISABLED_BORDER = "#D0DBE2"

# Color hex normalization map for R3 A1 consistency
COLOR_NORMALIZE = {
    "#EFF3F6": PALE,
    "#E4EFF1": PALE,
    "#E4F2EF": MINT,
    "#213C4C": NAVY,
    "#18384A": NAVY,
    "#92432E": RUST,
}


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


def make_adv_filter(seed: str, entity: str, field_expr: dict, where_cond: dict) -> dict:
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
    """Strict SemanticQuery v2 Categorical In filter (NO 'expr' wrapper inside Values!)."""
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
    return {"Comparison": {"ComparisonKind": kind, "Left": left, "Right": {"Literal": {"Value": right_lit}}}}


def clone_visual(template: dict, seed: str, x: float, y: float, w: float, h: float) -> dict:
    d = copy.deepcopy(template)
    d["name"] = vid(seed)
    d["position"] = {"x": x, "y": y, "z": 0, "width": w, "height": h, "tabOrder": 0}
    d.pop("filterConfig", None)
    return d


def upgrade_action_button(
    btn: dict,
    *,
    label: str | None = None,
    style: str | None = None,  # "amber" | "teal" | "navy"
    mode: str | None = None,
    target_page_id: str | None = None,
    tooltip_body: str | None = None,
    font_size: float = 9.5,
    h_align: str = "center",
) -> dict:
    """Configure an actionButton with 4 states, outline, Ctrl+Click tooltip, visualHeader=false."""
    vis = btn["visual"]
    objs = vis.setdefault("objects", {})
    vc = vis.setdefault("visualContainerObjects", {})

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
        label = " ".join(cur_text.split())
    if style is None:
        style = "amber" if cur_fill == AMBER else "teal"

    vlink_list = vc.setdefault("visualLink", [{"properties": {}}])
    vl_props = vlink_list[0].setdefault("properties", {})
    if mode is None:
        mode = vl_props.get("type", {}).get("expr", {}).get("Literal", {}).get("Value", "'PageNavigation'").strip("'")

    if tooltip_body is None:
        tooltip_body = vl_props.get("tooltip", {}).get("expr", {}).get("Literal", {}).get("Value", "''").strip("'")
    if not tooltip_body.lower().startswith("ctrl+click"):
        full_tip = f"Ctrl+click in Desktop (click in Reading View) — {tooltip_body}"
    else:
        full_tip = tooltip_body

    new_vl = {"show": L("true"), "type": S(mode), "tooltip": S(full_tip)}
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

    vc["visualLink"] = [{"properties": new_vl}]
    vc["visualHeader"] = [{"properties": {"show": L("false")}}]
    vc.pop("visualHeaderTooltip", None)
    vc["general"] = [{"properties": {"altText": S(full_tip)}}]
    vc.pop("border", None)  # actionButton uses native objects.outline

    palettes = {
        "amber": (AMBER, AMBER_HOVER, AMBER_PRESS, GOLD, GOLD_DARK, AMBER_BORDER, GOLD),
        "teal": (MINT, MINT_HOVER, MINT_PRESS, TEAL_TXT, NAVY, MINT_BORDER, TEAL),
        "navy": (PALE, PALE_HOVER, PALE_PRESS, NAVY, NAVY_DARK, PALE_BORDER, NAVY),
    }
    bg_def, bg_hov, bg_sel, txt_def, txt_hov, bdr_def, bdr_hov = palettes[style]

    objs["icon"] = [{"properties": {"show": L("false")}}]
    objs["outline"] = [
        {"properties": {"show": L("true")}},
        {"properties": {"lineColor": solid(bdr_def), "weight": L("1D")}, "selector": {"id": "default"}},
        {"properties": {"lineColor": solid(bdr_hov), "weight": L("1.5D")}, "selector": {"id": "hover"}},
        {"properties": {"lineColor": solid(bdr_hov), "weight": L("1.5D")}, "selector": {"id": "selected"}},
        {"properties": {"lineColor": solid(DISABLED_BORDER), "weight": L("1D")}, "selector": {"id": "disabled"}},
    ]
    objs["fill"] = [
        {"properties": {"show": L("true")}},
        {"properties": {"fillColor": solid(bg_def), "transparency": L("0D")}, "selector": {"id": "default"}},
        {"properties": {"fillColor": solid(bg_hov), "transparency": L("0D")}, "selector": {"id": "hover"}},
        {"properties": {"fillColor": solid(bg_sel), "transparency": L("0D")}, "selector": {"id": "selected"}},
        {"properties": {"fillColor": solid(DISABLED_BG), "transparency": L("0D")}, "selector": {"id": "disabled"}},
    ]
    fs = f"{font_size:g}D"
    objs["text"] = [
        {"properties": {"show": L("true")}},
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(txt_def),
                "fontSize": L(fs),
                "fontFamily": S("Arial"),
                "bold": L("true") if style == "navy" and font_size >= 10 else L("false"),
                "horizontalAlignment": S(h_align),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "default"},
        },
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(txt_hov),
                "fontSize": L(fs),
                "fontFamily": S("Arial"),
                "bold": L("true"),
                "horizontalAlignment": S(h_align),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "hover"},
        },
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(txt_hov),
                "fontSize": L(fs),
                "fontFamily": S("Arial"),
                "bold": L("true"),
                "horizontalAlignment": S(h_align),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "selected"},
        },
        {
            "properties": {
                "text": S(label),
                "fontColor": solid(DISABLED_TXT),
                "fontSize": L(fs),
                "fontFamily": S("Arial"),
                "horizontalAlignment": S(h_align),
                "verticalAlignment": S("middle"),
            },
            "selector": {"id": "disabled"},
        },
    ]
    return btn


def make_styled_textbox(
    template: dict,
    seed: str,
    x: float,
    y: float,
    w: float,
    h: float,
    paragraphs: list[dict],
    *,
    bg_hex: str | None = None,
    border_hex: str | None = None,
    radius: int = 4,
    alt_text: str = "",
) -> dict:
    tb = clone_visual(template, seed, x, y, w, h)
    tb["visual"]["objects"] = {"general": [{"properties": {"paragraphs": paragraphs}}]}
    vc = tb["visual"].setdefault("visualContainerObjects", {})
    vc["visualHeader"] = [{"properties": {"show": L("false")}}]
    vc.pop("visualHeaderTooltip", None)
    if alt_text:
        vc["general"] = [{"properties": {"altText": S(alt_text)}}]
    if bg_hex:
        vc["background"] = [{"properties": {"show": L("true"), "color": solid(bg_hex), "transparency": L("0D")}}]
    else:
        vc["background"] = [{"properties": {"show": L("false")}}]
    if border_hex:
        vc["border"] = [{"properties": {"show": L("true"), "color": solid(border_hex), "radius": L(f"{radius}D")}}]
    else:
        vc.pop("border", None)
    return tb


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
                                    "textStyle": {"fontFamily": "Arial", "fontSize": "17pt", "color": NAVY, "fontWeight": "bold"},
                                },
                                {
                                    "value": "    " + subtitle,
                                    "textStyle": {"fontFamily": "Arial", "fontSize": "9pt", "color": INK},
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
    vc["general"] = [{"properties": {"altText": S(f"{heading}. {subtitle}")}}]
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
    font_size: int = 20,
) -> dict:
    v = card["visual"]
    v["query"] = {"queryState": {"Values": {"projections": [proj]}}}
    v["objects"] = {
        "labels": [
            {
                "properties": {
                    "color": solid(fg_hex),
                    "fontFamily": S("Arial"),
                    "fontSize": L(f"{font_size}D"),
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
    bdr_col = NAVY if bg_hex == NAVY else CARD_BORDER
    vc["border"] = [{"properties": {"show": L("true"), "color": solid(bdr_col), "radius": L("4D")}}]
    if help_text:
        vc["general"] = [{"properties": {"altText": S(help_text)}}]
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
    title_fg: str = NAVY,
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
    vc["border"] = [{"properties": {"show": L("true"), "color": solid(CARD_BORDER), "radius": L("4D")}}]
    if help_text:
        vc["general"] = [{"properties": {"altText": S(help_text)}}]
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
    title_fg: str = NAVY,
    filters: list[dict] | None = None,
    help_text: str | None = None,
) -> dict:
    v = tbl["visual"]
    v["query"] = {
        "queryState": {"Values": {"projections": projections}},
        "sortDefinition": {"sort": [{"field": sort_field, "direction": sort_dir}]},
    }
    objs = v.setdefault("objects", {})
    objs["total"] = [
        {"properties": {"totals": L("true" if show_totals else "false"), "label": S("Total"), "fontSize": L("9.5D")}}
    ]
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
    vc["border"] = [{"properties": {"show": L("true"), "color": solid(CARD_BORDER), "radius": L("4D")}}]
    if help_text:
        vc["general"] = [{"properties": {"altText": S(help_text)}}]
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


def build_home_portal_page(templates: dict) -> tuple[dict, dict[str, dict]]:
    """Construct Page 0: 'Home · Navigation' Executive Portal."""
    pg = copy.deepcopy(templates["page"])
    pg["name"] = P_HOME_ID
    pg["displayName"] = "Home · Navigation"
    pg.pop("pageBinding", None)
    pg.pop("filterConfig", None)
    pg.pop("visibility", None)
    pg["visualInteractions"] = []
    vs: dict[str, dict] = {}

    # 1. Hero Title & Desktop Ctrl+Click Tip Pill (y=12..78)
    hero = make_styled_textbox(
        templates["title"],
        "home-hero",
        16, 12, 858, 66,
        [
            {
                "textRuns": [
                    {
                        "value": "NASDAX P-Card Analytics  ·  Executive Portal",
                        "textStyle": {"fontFamily": "Arial", "fontSize": "20pt", "color": NAVY, "fontWeight": "bold"},
                    }
                ]
            },
            {
                "textRuns": [
                    {
                        "value": "BUSI2111 Audit & Governance Suite  ·  March 2017 – November 2018  ·  49,008 pre-tax postings  ·  Zero-map compliant",
                        "textStyle": {"fontFamily": "Arial", "fontSize": "9.5pt", "color": MUTED},
                    }
                ]
            },
        ],
        alt_text="NASDAX P-Card Analytics Executive Portal covering Problems 1 to 7, audit extensions, and review queue.",
    )
    vs[hero["name"]] = hero

    tip = make_styled_textbox(
        templates["title"],
        "home-tip",
        886, 14, 378, 60,
        [
            {
                "textRuns": [
                    {
                        "value": "Desktop Navigation Tip  ·  Ctrl + Click",
                        "textStyle": {"fontFamily": "Arial", "fontSize": "9.5pt", "color": GOLD, "fontWeight": "bold"},
                    }
                ]
            },
            {
                "textRuns": [
                    {
                        "value": "Hold Ctrl + Click any button in Desktop Edit Mode (single click works in Reading View / Service).",
                        "textStyle": {"fontFamily": "Arial", "fontSize": "8.5pt", "color": INK},
                    }
                ]
            },
        ],
        bg_hex=AMBER,
        border_hex=AMBER_BORDER,
        radius=5,
        alt_text="Hold Ctrl plus click on buttons in Power BI Desktop Edit Mode, or single click in Reading View.",
    )
    vs[tip["name"]] = tip

    # 2. Row 1: Five Live Model-Bound Executive KPI Cards (y=88..168, h=80, w=240 each)
    kpi_specs = [
        (
            "home-kpi-spend", 16, "Net P-Card spend (USD)",
            msr_proj("TRANSACTIONS", "Scattersumamount", "Net P-Card spend (USD)"),
            NAVY, WHITE, 2,
            "Full-period company net pre-tax spend ($6,876,303.63 across 21 posting months, Mar 2017–Nov 2018).",
        ),
        (
            "home-kpi-posts", 268, "Total postings",
            msr_proj("TRANSACTIONS", "Total Transactions", "Total postings"),
            PALE, NAVY, 0,
            "49,008 unique transaction numbers (T#) across USA (96.36% spend) and INT (3.64% spend).",
        ),
        (
            "home-kpi-emps", 520, "Active cardholders",
            msr_proj("TRANSACTIONS", "Total Cardholders", "Active cardholders"),
            PALE, NAVY, 0,
            "464 distinct employees (EMPID) with P-Card activity during Mar 2017–Nov 2018.",
        ),
        (
            "home-kpi-tax", 772, "Sales tax paid (TAX col)",
            sum_proj("TRANSACTIONS", "TAX", "Sales tax paid (USD)"),
            MINT, TEAL, 2,
            "$30,284.84 across 7,636 taxed postings — previously unused TAX column audited on 'Tax & cutoff audit'.",
        ),
        (
            "home-kpi-queue", 1024, "Review queue items ($2.5k)",
            msr_proj("Review cases", "Queue count", "Review queue items"),
            AMBER, GOLD, 0,
            "4,848 flagged postings at default $2,500 threshold (88 high charges, 3,862 duplicate-group rows, 898 credits).",
        ),
    ]
    for seed, x, title, proj, bg, fg, prec, help_txt in kpi_specs:
        c = configure_card(
            clone_visual(templates["card"], seed, x, 88, 240, 80),
            title, proj, bg, fg, precision=prec, help_text=help_txt, font_size=18,
        )
        vs[c["name"]] = c

    # 3. Three Structured Navigation Columns (y=184..632)
    def col_banner(seed: str, x: float, w: float, bg: str, heading: str, sub: str) -> dict:
        return make_styled_textbox(
            templates["title"],
            seed,
            x, 184, w, 46,
            [
                {
                    "textRuns": [
                        {"value": heading, "textStyle": {"fontFamily": "Arial", "fontSize": "11pt", "color": WHITE, "fontWeight": "bold"}}
                    ]
                },
                {
                    "textRuns": [
                        {"value": sub, "textStyle": {"fontFamily": "Arial", "fontSize": "8.5pt", "color": "#E6EEF3"}}
                    ]
                },
            ],
            bg_hex=bg,
            border_hex=bg,
            radius=4,
            alt_text=f"{heading} — {sub}",
        )

    # Column 1 (x=16, w=406): Core Syllabus Baseline (Problems 1-5)
    b1 = col_banner(
        "home-col1-hdr", 16, 406, NAVY,
        "1 · Core Syllabus Baseline (Problems 1–5)",
        "Verified pre-tax totals, categories, airline credits & $50k FY cap",
    )
    vs[b1["name"]] = b1

    c1_buttons = [
        ("home-nav-p1", 242, "Problem 1 · Overall Summary ($6.88M / 49,008) →", P0_ID, "Open Problem 1: Overall company KPIs, 21-month spend trend, and USA/INT share."),
        ("home-nav-p2", 322, "Problem 2 · Spend by Category (Hotels #1 $651k) →", P1_ID, "Open Problem 2: 220 merchant categories ranked by net pre-tax spend."),
        ("home-nav-p3", 402, "Problem 3 · Volume & Avg (Restaurants 5,268) →", P2_ID, "Open Problem 3: 220 merchant categories ranked by transaction count and average value."),
        ("home-nav-p4", 482, "Problem 4 · Airline Credits (3 Emps ≥3 Refunds) →", P3_ID, "Open Problem 4: Cardholders with >=3 airline credits (EMP 348, 362, 198) and transaction evidence."),
        ("home-nav-p5", 562, "Problem 5 · FY17/18 >$50k Cap (10 Emps · $257k) →", P4_ID, "Open Problem 5: Ten cardholders exceeding the fixed $50,000 FY2017/18 limit."),
    ]
    for seed, y, label, dest, tip_txt in c1_buttons:
        btn = upgrade_action_button(
            clone_visual(templates["button"], seed, 16, y, 406, 68),
            label="  " + label, style="navy", mode="PageNavigation", target_page_id=dest,
            tooltip_body=tip_txt, font_size=10.5, h_align="left",
        )
        vs[btn["name"]] = btn

    # Column 2 (x=438, w=404): Analytical Dashboards (Problems 6-7)
    b2 = col_banner(
        "home-col2-hdr", 438, 404, TEAL,
        "2 · Analytical Dashboards (Problems 6–7)",
        "Category triage scatter, supplier concentration & spend bridge",
    )
    vs[b2["name"]] = b2

    c2_blocks = [
        (
            "home-nav-p6", 242, "Problem 6 · Category Triage Scatter (≥100) →", P5_ID,
            "Open Problem 6 Analysis: Scatter plot of 70 categories (>=100 transactions) and 245-word insight narrative.",
            "Plots transaction count vs. average value for 70 categories (≥100 txns). Separates high-volume Restaurants ($81.71 avg) from high-value Hotels ($300.77 avg) & Misc. Publishing ($450.72 avg).",
        ),
        (
            "home-nav-p7d1", 376, "Problem 7 D1 · Procurement Concentration →", P6_ID,
            "Open Problem 7 Dashboard 1: Top-5 supplier concentration, fixed INT April 2018 persistence, US geography & receipt lookup.",
            "Top-5 vendor share (10.39% / $714k), fixed INT April 2018 persistence check (83.36% vs. 1.30% in other 20 months), US state/city audit sampling (IL 51.8% txns), and interactive receipt drilldown.",
        ),
        (
            "home-nav-p7d2", 510, "Problem 7 D2 · Apr–Jun Spending Drivers →", P7_ID,
            "Open Problem 7 Dashboard 2: Waterfall bridge of the -$146,680.31 drop from April to June 2018 and credit adjustment check.",
            "Waterfall bridge explaining the -$146,680.31 (-35.98%) April-to-June decline, credit-adjusted sensitivity (-$133,613.19 ex two airline credits), and signed $13,000 United Airlines receipt check.",
        ),
    ]
    for seed, y, label, dest, tip_txt, caption in c2_blocks:
        btn = upgrade_action_button(
            clone_visual(templates["button"], seed, 438, y, 404, 46),
            label="  " + label, style="teal", mode="PageNavigation", target_page_id=dest,
            tooltip_body=tip_txt, font_size=10.5, h_align="left",
        )
        vs[btn["name"]] = btn
        cap = make_styled_textbox(
            templates["title"],
            f"{seed}-cap",
            438, y + 50, 404, 70,
            [{"textRuns": [{"value": caption, "textStyle": {"fontFamily": "Arial", "fontSize": "8.8pt", "color": INK}}]}],
            bg_hex=PANEL_BG, border_hex=CARD_BORDER, radius=4, alt_text=caption,
        )
        vs[cap["name"]] = cap

    # Column 3 (x=858, w=406): Critical Thinking & Control Queue (Beyond Guideline)
    b3 = col_banner(
        "home-col3-hdr", 858, 406, GOLD,
        "3 · Critical Thinking & Control Queue (Bonus)",
        "Unused TAX audit, FY19 cap radar, Amazon 506 names & triage",
    )
    vs[b3["name"]] = b3

    c3_blocks = [
        (
            "home-nav-p10", 242, "Tax & Cutoff Audit · $30.3k TAX & FY Lag →", P10_ID,
            "Open Tax & cutoff audit: Unused TAX column ($30,285), >100% AZ utility anomalies, and FY17/18 Saturday June 30 cutoff spillover.",
            "Audits the previously unused TAX column ($30,285; IL $18.2k; 5 Republic Services AZ rows >100% tax) and proves Saturday June 30 cutoff spilled $23,446 (149 postings) into Monday July 2 (FY18/19).",
        ),
        (
            "home-nav-p11", 376, "FY19 Pace & Vendor · Cap Radar & Splits →", P11_ID,
            "Open FY19 pace & vendor: Early-warning 5M cap radar (8 emps >= $20.8k), 506 Amazon names ($279.5k true #1), and 79 same-day split batches.",
            "Flags 8 FY18/19 cardholders on >$50k pace (EMP 190 & 22 already breached in 5M), consolidates 506 Amazon names ($279.5k true #1 vendor), and exposes 79 same-day split batches (EMP 308 $73.9k).",
        ),
        (
            "home-nav-p8", 510, "Review Queue · Interactive Controls & Drill →", P8_ID,
            "Open Review queue: Dynamic charge threshold slider, 1,241 duplicate groups, 898 credit items, Case evidence drillthrough, and exportable handoff.",
            "Operational triage console: adjustable charge threshold (default $2,500: 88 items / $369.8k), 1,241 same-day duplicate groups, 898 credits, drillthrough to hidden 'Case evidence', and CSV handoff.",
        ),
    ]
    for seed, y, label, dest, tip_txt, caption in c3_blocks:
        btn = upgrade_action_button(
            clone_visual(templates["button"], seed, 858, y, 406, 46),
            label="  " + label, style="amber", mode="PageNavigation", target_page_id=dest,
            tooltip_body=tip_txt, font_size=10.5, h_align="left",
        )
        vs[btn["name"]] = btn
        cap = make_styled_textbox(
            templates["title"],
            f"{seed}-cap",
            858, y + 50, 406, 70,
            [{"textRuns": [{"value": caption, "textStyle": {"fontFamily": "Arial", "fontSize": "8.8pt", "color": INK}}]}],
            bg_hex=AMBER_TINT, border_hex=AMBER_SOFT_BDR, radius=4, alt_text=caption,
        )
        vs[cap["name"]] = cap

    # 4. Bottom Semantic Color Legend & Governance Footer (y=646..704, w=1248, h=58)
    footer = make_styled_textbox(
        templates["title"],
        "home-footer",
        16, 646, 1248, 58,
        [
            {
                "textRuns": [
                    {"value": "Semantic Color Architecture:   ", "textStyle": {"fontFamily": "Arial", "fontSize": "9.2pt", "color": NAVY, "fontWeight": "bold"}},
                    {"value": "■ Navy ", "textStyle": {"fontFamily": "Arial", "fontSize": "9.2pt", "color": NAVY, "fontWeight": "bold"}},
                    {"value": "Baseline KPIs & Totals     ", "textStyle": {"fontFamily": "Arial", "fontSize": "9pt", "color": INK}},
                    {"value": "■ Teal ", "textStyle": {"fontFamily": "Arial", "fontSize": "9.2pt", "color": TEAL, "fontWeight": "bold"}},
                    {"value": "Analytical Drill & Drivers     ", "textStyle": {"fontFamily": "Arial", "fontSize": "9pt", "color": INK}},
                    {"value": "■ Rust ", "textStyle": {"fontFamily": "Arial", "fontSize": "9.2pt", "color": RUST, "fontWeight": "bold"}},
                    {"value": "Decreases, Credits & High-Risk Alerts     ", "textStyle": {"fontFamily": "Arial", "fontSize": "9pt", "color": INK}},
                    {"value": "■ Amber ", "textStyle": {"fontFamily": "Arial", "fontSize": "9.2pt", "color": GOLD, "fontWeight": "bold"}},
                    {"value": "Interactive Controls, Filters & Review Queue", "textStyle": {"fontFamily": "Arial", "fontSize": "9pt", "color": INK}},
                ]
            },
            {
                "textRuns": [
                    {
                        "value": "Audit Scope & Integrity: All Problems 1–7 metrics use unmodified compiled model measures (pre-tax signed USD; 49,008 unique T#; 0 map visuals; P6 & P7 narratives strictly ≤ 600 words). Hidden drillthrough 'Case evidence' launches from Review queue.",
                        "textStyle": {"fontFamily": "Arial", "fontSize": "8.4pt", "color": MUTED},
                    }
                ]
            },
        ],
        bg_hex=PANEL_BG,
        border_hex=CARD_BORDER,
        radius=4,
        alt_text="Semantic color legend and audit scope compliance summary.",
    )
    vs[footer["name"]] = footer

    return pg, vs


def build_innovation_pages_with_home(templates: dict) -> dict[str, tuple[dict, dict[str, dict]]]:
    """Construct Page 10 (Tax & cutoff audit) and Page 11 (FY19 pace & vendor) with ← Home & English Total."""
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

    h10 = set_header_textbox(
        clone_visual(templates["title"], "p10-title", 12, 5, 680, 35),
        "Tax & cutoff audit",
        "Unused TAX ($30.3k)  ·  Non-profit tax check  ·  FY17/18 cutoff lag",
    )
    p10_vs[h10["name"]] = h10

    b10_home = upgrade_action_button(
        clone_visual(templates["button"], "p10-home", 702, 7, 78, 28),
        label="← Home", style="navy", mode="PageNavigation", target_page_id=P_HOME_ID,
        tooltip_body="Return to Home · Navigation executive portal.",
    )
    b10_back = upgrade_action_button(
        clone_visual(templates["button"], "p10-back", 788, 7, 80, 28),
        label="← Back", style="teal", mode="Back",
        tooltip_body="Return to your previous page.",
    )
    b10_p11 = upgrade_action_button(
        clone_visual(templates["button"], "p10-p11", 876, 7, 226, 28),
        label="FY19 pace & vendor →", style="teal", mode="PageNavigation", target_page_id=P11_ID,
        tooltip_body="Open FY18/19 cap-breach radar, Amazon 506-name consolidation, and same-day split batches.",
    )
    b10_q = upgrade_action_button(
        clone_visual(templates["button"], "p10-queue", 1110, 7, 158, 28),
        label="Review queue →", style="amber", mode="PageNavigation", target_page_id=P8_ID,
        tooltip_body="Open the transaction review queue.",
    )
    for b in (b10_home, b10_back, b10_p11, b10_q):
        p10_vs[b["name"]] = b

    f_tax_pos = make_adv_filter("p10-f-tax-pos", "TRANSACTIONS", col_expr("TRANSACTIONS", "TAX"), cmp_cond(1, col_expr("TRANSACTIONS", "TAX", src="t"), "0D"))
    f_state_il = make_cat_filter("p10-f-il", "TRANSACTIONS", "STATE", ["'IL'"])
    f_cutoff_mon = make_adv_filter("p10-f-mon0702", "TRANSACTIONS", col_expr("TRANSACTIONS", "DATE"), cmp_cond(0, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-07-02T00:00:00'"))
    f_cutoff_win = make_adv_filter(
        "p10-f-cutoff-win", "TRANSACTIONS", col_expr("TRANSACTIONS", "DATE"),
        {
            "And": {
                "Left": cmp_cond(2, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-06-28T00:00:00'"),
                "Right": cmp_cond(4, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-07-03T00:00:00'"),
            }
        },
    )
    f_tax_gt100 = make_adv_filter("p10-f-tax-gt100", "TRANSACTIONS", col_expr("TRANSACTIONS", "TAX"), cmp_cond(1, col_expr("TRANSACTIONS", "TAX", src="t"), "100D"))

    c10_1 = configure_card(clone_visual(templates["card"], "p10-c1", 12, 48, 298, 86), "Total tax paid (USD)", sum_proj("TRANSACTIONS", "TAX", "Total tax paid (USD)"), NAVY, WHITE, precision=2, help_text="Full-period sum of TRANSACTIONS[TAX] ($30,284.84). Previously unused column across all 10 baseline pages.")
    c10_2 = configure_card(clone_visual(templates["card"], "p10-c2", 322, 48, 298, 86), "Tax-charged postings (TAX > 0)", msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Taxed postings"), PALE, NAVY, precision=0, filters=[f_tax_pos], help_text="7,636 postings carried positive sales/service tax; verify non-profit exemption certificates.")
    c10_3 = configure_card(clone_visual(templates["card"], "p10-c3", 632, 48, 306, 86), "Illinois (HQ state) tax USD", sum_proj("TRANSACTIONS", "TAX", "Illinois tax USD"), AMBER, GOLD, precision=2, filters=[f_state_il], help_text="Illinois accounts for $18,176.09 (60.0%) of total tax paid across 5,142 postings.")
    c10_4 = configure_card(clone_visual(templates["card"], "p10-c4", 950, 48, 318, 86), "FY cutoff Mon 2018-07-02 USD", msr_proj("TRANSACTIONS", "Scattersumamount", "Mon 2018-07-02 USD"), MINT, TEAL_TXT, precision=2, filters=[f_cutoff_mon], help_text="June 30, 2018 was Saturday (0 bank postings). Weekend swipes batch-posted Monday July 2 ($23,446.38 across 149 postings), crossing into FY18/19.")
    for c in (c10_1, c10_2, c10_3, c10_4):
        p10_vs[c["name"]] = c

    ch10_st = configure_bar(clone_visual(templates["bar"], "p10-bar-state", 12, 146, 396, 246), "Tax paid by state (USD) · IL & AZ lead", col_proj("TRANSACTIONS", "STATE", "State"), sum_proj("TRANSACTIONS", "TAX", "Tax USD"), TEAL, agg_sum_expr("TRANSACTIONS", "TAX"), "Descending", title_bg=MINT, filters=[copy.deepcopy(f_tax_pos)], help_text="IL ($18.2k) reflects HQ volume; AZ ($7.5k on $16.0k spend = 47.0% effective tax) flags Republic Services data anomalies.")
    ch10_cat = configure_bar(clone_visual(templates["bar"], "p10-bar-cat", 420, 146, 432, 246), "Tax paid by category (USD) · Utilities 49% rate", col_proj("TRANSACTIONS", "CATEGORY", "Category"), sum_proj("TRANSACTIONS", "TAX", "Tax USD"), RUST, agg_sum_expr("TRANSACTIONS", "TAX"), "Descending", title_bg=AMBER, title_fg=GOLD, filters=[copy.deepcopy(f_tax_pos)], help_text="Utilities account for $7,469.36 of tax on just 48 postings (48.95% average tax rate), indicating bank Level-2 tax-field anomalies.")
    ch10_cut = configure_bar(clone_visual(templates["bar"], "p10-bar-cutoff", 864, 146, 404, 246), "FY17/18 cutoff (Jun 28–Jul 3, 2018 · Sat/Sun = 0)", col_proj("TRANSACTIONS", "DATE", "Posting date"), msr_proj("TRANSACTIONS", "Scattersumamount", "Net USD"), NAVY, col_expr("TRANSACTIONS", "DATE"), "Ascending", title_bg=PALE, filters=[f_cutoff_win], help_text="0 postings occur on Saturday/Sunday across the entire dataset. June 30, 2018 was Saturday; $23,446.38 spilled into Monday July 2, 2018 (FY18/19).")
    for ch in (ch10_st, ch10_cat, ch10_cut):
        p10_vs[ch["name"]] = ch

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
        t10_cols, [74, 92, 58, 250, 56, 380, 124, 114],
        agg_sum_expr("TRANSACTIONS", "TAX"), "Descending",
        show_totals=True, title_bg=AMBER, title_fg=GOLD, filters=[f_tax_gt100],
        help_text="54 postings have TAX > $100 ($11,415.37 total). Includes 5 Republic Services (AZ) rows where TAX exceeds AMOUNT (133%-292%) and TAX=AMOUNT (100%) feed errors.",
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
        clone_visual(templates["title"], "p11-title", 12, 5, 680, 35),
        "FY19 pace & vendor radar",
        "5M run-rate cap alerts  ·  506 Amazon names  ·  Same-day split batches",
    )
    p11_vs[h11["name"]] = h11

    b11_home = upgrade_action_button(
        clone_visual(templates["button"], "p11-home", 702, 7, 78, 28),
        label="← Home", style="navy", mode="PageNavigation", target_page_id=P_HOME_ID,
        tooltip_body="Return to Home · Navigation executive portal.",
    )
    b11_back = upgrade_action_button(
        clone_visual(templates["button"], "p11-back", 788, 7, 80, 28),
        label="← Back", style="teal", mode="Back",
        tooltip_body="Return to your previous page.",
    )
    b11_p10 = upgrade_action_button(
        clone_visual(templates["button"], "p11-p10", 876, 7, 192, 28),
        label="← Tax & cutoff audit", style="teal", mode="PageNavigation", target_page_id=P10_ID,
        tooltip_body="Open Tax & cutoff audit page.",
    )
    b11_q = upgrade_action_button(
        clone_visual(templates["button"], "p11-queue", 1076, 7, 192, 28),
        label="Open review queue →", style="amber", mode="PageNavigation", target_page_id=P8_ID,
        tooltip_body="Open transaction screening and drillthrough queue.",
    )
    for b in (b11_home, b11_back, b11_p10, b11_q):
        p11_vs[b["name"]] = b

    f_fy19_dates = make_adv_filter(
        "p11-f-fy19", "TRANSACTIONS", col_expr("TRANSACTIONS", "DATE"),
        {
            "And": {
                "Left": cmp_cond(2, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-07-01T00:00:00'"),
                "Right": cmp_cond(4, col_expr("TRANSACTIONS", "DATE", src="t"), "datetime'2018-11-30T00:00:00'"),
            }
        },
    )
    f_pace_50k = make_adv_filter("p11-f-pace50k", "TRANSACTIONS", msr_expr("TRANSACTIONS", "Scattersumamount"), cmp_cond(2, msr_expr("TRANSACTIONS", "Scattersumamount", src="t"), "20833.33D"))
    f_amazon = make_cat_filter("p11-f-amzn", "TRANSACTIONS", "MERCHANT", load_amazon_literals())
    f_amt_pos = make_adv_filter("p11-f-amtpos", "TRANSACTIONS", col_expr("TRANSACTIONS", "AMOUNT"), cmp_cond(1, col_expr("TRANSACTIONS", "AMOUNT", src="t"), "0D"))
    f_cnt_ge4 = make_adv_filter("p11-f-cntge4", "TRANSACTIONS", msr_expr("TRANSACTIONS", "ScatterNumberTransactions"), cmp_cond(2, msr_expr("TRANSACTIONS", "ScatterNumberTransactions", src="t"), "4L"))
    f_sum_gt2500 = make_adv_filter("p11-f-sumgt2500", "TRANSACTIONS", msr_expr("TRANSACTIONS", "Scattersumamount"), cmp_cond(1, msr_expr("TRANSACTIONS", "Scattersumamount", src="t"), "2500D"))

    c11_1 = configure_card(clone_visual(templates["card"], "p11-c1", 12, 48, 298, 86), "FY18/19 5M YTD spend (USD)", msr_proj("TRANSACTIONS", "Scattersumamount", "FY18/19 YTD USD"), NAVY, WHITE, precision=2, filters=[copy.deepcopy(f_fy19_dates)], help_text="Partial fiscal year Jul 1–Nov 30, 2018 ($1,629,347.34 across 11,828 postings). Annualize carefully before comparing to 12-month FY17/18.")
    c11_2 = configure_card(clone_visual(templates["card"], "p11-c2", 322, 48, 298, 86), "FY18/19 active cardholders", msr_proj("TRANSACTIONS", "Total Cardholders", "FY18/19 cardholders"), PALE, NAVY, precision=0, filters=[copy.deepcopy(f_fy19_dates)], help_text="334 active cardholders in Jul–Nov 2018; 8 are on pace to breach $50,000 (2 already over $50k in 5 months).")
    c11_3 = configure_card(clone_visual(templates["card"], "p11-c3", 632, 48, 306, 86), "Amazon family net (506 names)", msr_proj("TRANSACTIONS", "Scattersumamount", "Amazon family USD"), AMBER, GOLD, precision=2, filters=[copy.deepcopy(f_amazon)], help_text="Consolidating all 506 AMAZON/AMZN statement variants reveals $279,514.29 — overtaking United Airlines ($250,446.68) as NASDAX's true #1 vendor.")
    c11_4 = configure_card(clone_visual(templates["card"], "p11-c4", 950, 48, 318, 86), "Amazon family postings", msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Amazon postings"), MINT, TEAL_TXT, precision=0, filters=[copy.deepcopy(f_amazon)], help_text="3,864 postings (7.88% of all company transactions) fragmented across 506 statement names — enterprise consolidation opportunity.")
    for c in (c11_1, c11_2, c11_3, c11_4):
        p11_vs[c["name"]] = c

    ch11_pace = configure_bar(
        clone_visual(templates["bar"], "p11-bar-pace", 12, 146, 618, 262),
        "FY18/19 early-warning radar (5M YTD >= $20,833 = $50k/yr pace · 190 & 22 already >$50k)",
        col_proj("TRANSACTIONS", "EMPID", "Employee"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "5M YTD USD"),
        RUST, msr_expr("TRANSACTIONS", "Scattersumamount"), "Descending",
        title_bg=AMBER, title_fg=GOLD, show_labels=True,
        filters=[copy.deepcopy(f_fy19_dates), f_pace_50k],
        help_text="Proactive preventive control: linear 5-month pace threshold ($50,000 * 5/12 = $20,833.33) flags 8 cardholders (6 NEW vs FY17/18). EMP 190 ($80.6k) & EMP 22 ($69.2k, $0 in FY17/18) already breached $50k; EMP 195 ($49.3k) is $711 away.",
    )
    p11_vs[ch11_pace["name"]] = ch11_pace

    t11_amzn_cols = [
        col_proj("TRANSACTIONS", "MERCHANT", "Amazon statement name"),
        msr_proj("TRANSACTIONS", "ScatterNumberTransactions", "Postings"),
        msr_proj("TRANSACTIONS", "Scattersumamount", "Net USD"),
    ]
    t11_amzn = configure_table(
        clone_visual(templates["table"], "p11-tbl-amzn", 642, 146, 626, 262),
        "Amazon fragmentation audit (506 names · total $279,514 > United Airlines $250,447)",
        t11_amzn_cols, [360, 100, 130], msr_expr("TRANSACTIONS", "Scattersumamount"), "Descending",
        show_totals=True, title_bg=MINT, filters=[copy.deepcopy(f_amazon)],
        help_text="Every statement string containing AMAZON or AMZN (506 distinct strings, 0 false positives). Order-suffixed strings hide $53.8k beyond top two names.",
    )
    p11_vs[t11_amzn["name"]] = t11_amzn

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
        t11_split_cols, [120, 100, 620, 175, 200], msr_expr("TRANSACTIONS", "Scattersumamount"), "Descending",
        show_totals=True, title_bg=PALE, filters=[f_amt_pos, f_cnt_ge4, f_sum_gt2500],
        help_text="Single-posting $2,500 rules miss same-day multi-posting batches. Top row: EMP 308 posted 51 consecutive $1,449.81 United Airlines charges ($73,940.31) on 2018-04-19.",
    )
    p11_vs[t11_split["name"]] = t11_split

    new_pages[P11_ID] = (p11_page, p11_vs)
    return new_pages


def normalize_hex_in_obj(obj) -> None:
    """Recursively normalize off-brand hex drift inside styling dicts (never touches queries/filters)."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "Value" and isinstance(v, str) and len(v) == 9 and v.startswith("'#") and v.endswith("'"):
                upper = v[1:-1].upper()
                if upper in COLOR_NORMALIZE:
                    obj[k] = f"'{COLOR_NORMALIZE[upper]}'"
            elif k == "color" and isinstance(v, str) and v.startswith("#"):
                upper = v.upper()
                if upper in COLOR_NORMALIZE:
                    obj[k] = COLOR_NORMALIZE[upper]
            else:
                normalize_hex_in_obj(v)
    elif isinstance(obj, list):
        for item in obj:
            normalize_hex_in_obj(item)


def apply_r3_polish_and_home_buttons(entries: dict[str, bytes], templates: dict) -> None:
    """Apply baseline-safe R3 aesthetics polish + consistent ← Home buttons across Pages 0-9."""
    # Helper to load/save a visual JSON
    def load_v(pid: str, vname: str) -> dict:
        return json.loads(entries[f"{PAGES_DIR}{pid}/visuals/{vname}/visual.json"].decode("utf-8-sig"))

    def save_v(pid: str, v: dict) -> None:
        entries[f"{PAGES_DIR}{pid}/visuals/{v['name']}/visual.json"] = serial(v)

    def make_home_btn(seed: str, x: float, y: float, w: float, h: float) -> dict:
        return upgrade_action_button(
            clone_visual(templates["button"], seed, x, y, w, h),
            label="← Home", style="navy", mode="PageNavigation", target_page_id=P_HOME_ID,
            tooltip_body="Return to Home · Navigation executive portal.",
        )

    # --- 1. Global R3 A1/A7 visual pass on all baseline Pages 0-9 ---
    DATA_VISUAL_TYPES = {
        "card", "cardVisual", "tableEx", "clusteredBarChart",
        "lineChart", "donutChart", "waterfallChart", "scatterChart", "slicer",
    }
    RIGHT_PANELS = {
        (P6_ID, "ea7cad33200d0d1b5b8d"),
        (P7_ID, "cfbc40f976a3ae12b6e6"),
        (P8_ID, "641da60f06af592019d8"),
        (P9_ID, "114c047a3436ac0a38e0"),
    }
    HEADER_TEXTBOXES = {
        (P0_ID, "p1header000000000001"),
        (P1_ID, "p2header000000000001"),
        (P2_ID, "p3header000000000001"),
        (P3_ID, "p4header000000000001"),
        (P4_ID, "p5header000000000001"),
        (P6_ID, "34264be35e46044b1911"),
        (P6_ID, "d7100000000000000004"),
        (P7_ID, "ba216c0015473a0eebe2"),
        (P8_ID, "f307851d784230a752a5"),
        (P8_ID, "60b4861d3bb54934479b"),
        (P9_ID, "99f93c46ca392568fb41"),
    }

    for name in list(entries.keys()):
        if not (name.startswith(PAGES_DIR) and name.endswith("/visual.json")):
            continue
        parts = name.split("/")
        pid, vname = parts[3], parts[5]
        v = json.loads(entries[name].decode("utf-8-sig"))
        vis = v["visual"]
        vt = vis["visualType"]
        vc = vis.setdefault("visualContainerObjects", {})

        # Normalize palette hex drift in styling only (NEVER query/filterConfig!)
        if "objects" in vis and vt != "textbox":
            normalize_hex_in_obj(vis["objects"])
        normalize_hex_in_obj(vc)

        # Repair all existing actionButtons (R2)
        if vt == "actionButton":
            upgrade_action_button(v)
        # Add clean subtle 1px rounded borders to data containers (R3 A1)
        elif vt in DATA_VISUAL_TYPES:
            bg_col = (
                vc.get("background", [{}])[0]
                .get("properties", {})
                .get("color", {})
                .get("solid", {})
                .get("color", {})
                .get("expr", {})
                .get("Literal", {})
                .get("Value", "")
                .strip("'")
                .upper()
            )
            bdr_col = NAVY if bg_col == NAVY else CARD_BORDER
            vc["border"] = [{"properties": {"show": L("true"), "color": solid(bdr_col), "radius": L("4D")}}]
        # Hide cluttering visualHeader on non-data header textboxes (R3 A7)
        elif (pid, vname) in HEADER_TEXTBOXES:
            vc["visualHeader"] = [{"properties": {"show": L("false")}}]
            vc.pop("visualHeaderTooltip", None)
        # Frame right-hand executive narrative panels cleanly (R3 A1/A7)
        elif (pid, vname) in RIGHT_PANELS:
            v["position"]["x"] = 988
            v["position"]["y"] = 6
            v["position"]["width"] = 282
            v["position"]["height"] = 700
            vc["background"] = [{"properties": {"show": L("true"), "color": solid(PANEL_BG), "transparency": L("0D")}}]
            vc["border"] = [{"properties": {"show": L("true"), "color": solid(CARD_BORDER), "radius": L("4D")}}]
            vc["visualHeader"] = [{"properties": {"show": L("false")}}]
            vc.pop("visualHeaderTooltip", None)

        entries[name] = serial(v)

    # --- 2. Pages 0-4 (Problems 1-5): narrow header slightly & add ← Home button ---
    for pid, hdr_id, seed in [
        (P0_ID, "p1header000000000001", "p0-home-btn"),
        (P1_ID, "p2header000000000001", "p1-home-btn"),
        (P2_ID, "p3header000000000001", "p2-home-btn"),
        (P3_ID, "p4header000000000001", "p3-home-btn"),
        (P4_ID, "p5header000000000001", "p4-home-btn"),
    ]:
        hdr = load_v(pid, hdr_id)
        hdr["position"]["width"] = 936
        save_v(pid, hdr)
        save_v(pid, make_home_btn(seed, 974, 18, 96, 30))

    # --- 3. Problem 4 (R3 A8): hide empty orphan 'Total' row on both tables ---
    for p4_tbl_id in ("737e01532b2fd17fa0cd", "718ff78ae6dd111907f0"):
        tbl = load_v(P3_ID, p4_tbl_id)
        tbl["visual"].setdefault("objects", {})["total"] = [{"properties": {"totals": L("false")}}]
        save_v(P3_ID, tbl)

    # --- 4. Problem 6 Analysis (R3 A6): branded header, Home & Review queue buttons, framed visuals ---
    p5_scatter = load_v(P5_ID, "1131d46e7d9ddbe90600")
    p5_scatter["position"]["y"] = 52
    p5_scatter["position"]["height"] = 650
    p5_sc_vc = p5_scatter["visual"].setdefault("visualContainerObjects", {})
    p5_sc_vc["title"] = [
        {
            "properties": {
                "show": L("true"),
                "text": S("Transaction count and average spend by merchant category"),
                "fontColor": solid(NAVY),
                "background": solid(MINT),
                "fontSize": L("10.5D"),
                "fontFamily": S("Arial"),
                "bold": L("true"),
            }
        }
    ]
    save_v(P5_ID, p5_scatter)

    p5_tb = load_v(P5_ID, "00618c84b76bcb37bbdd")
    p5_tb["position"]["y"] = 52
    p5_tb["position"]["height"] = 650
    p5_tb_vc = p5_tb["visual"].setdefault("visualContainerObjects", {})
    p5_tb_vc["background"] = [{"properties": {"show": L("true"), "color": solid(PANEL_BG), "transparency": L("0D")}}]
    p5_tb_vc["border"] = [{"properties": {"show": L("true"), "color": solid(CARD_BORDER), "radius": L("4D")}}]
    p5_tb_vc["visualHeader"] = [{"properties": {"show": L("false")}}]
    p5_tb_vc.pop("visualHeaderTooltip", None)
    save_v(P5_ID, p5_tb)

    p5_hdr = set_header_textbox(
        clone_visual(templates["title"], "p5-header-bar", 12, 6, 956, 36),
        "Category triage analysis",
        "70 categories (≥100 postings)  ·  frequency vs. average spend  ·  pre-tax USD",
    )
    save_v(P5_ID, p5_hdr)
    save_v(P5_ID, make_home_btn("p5-home-btn", 982, 9, 96, 28))
    p5_q_btn = upgrade_action_button(
        clone_visual(templates["button"], "p5-queue-btn", 1088, 9, 180, 28),
        label="Open review queue →", style="amber", mode="PageNavigation", target_page_id=P8_ID,
        tooltip_body="Open transaction screening with an adjustable charge threshold and exportable case handoff.",
    )
    save_v(P5_ID, p5_q_btn)

    # --- 5. Problem 7 Dashboard 1 (R3 A2 + A8 + ← Home) ---
    p6_hdr = load_v(P6_ID, "34264be35e46044b1911")
    p6_hdr["position"]["width"] = 552
    save_v(P6_ID, p6_hdr)
    save_v(P6_ID, make_home_btn("p6-home-btn", 572, 7, 78, 28))

    # Row 1: y=46, h=100 (preserves slider >= 100px!)
    for v_id in (
        "1e3baddaa2b8f1c80cdb",  # Country slicer
        "9d9c7b422d05fd789ab7",  # Posting date range slider (h=100 >= 100)
        "8fe262fd2ec15b63972e",  # Top five share
        "41c09560c2aa956f19e6",  # Top five net USD
        "be40284299c23cca9f70",  # Scope net USD
        "d7100000000000000001",  # Postings
    ):
        vv = load_v(P6_ID, v_id)
        vv["position"]["y"] = 46
        vv["position"]["height"] = 100
        save_v(P6_ID, vv)

    # Row 2: y=154..300 (h=146)
    p6_line = load_v(P6_ID, "65f8406814a7878a56c8")
    p6_line["position"]["y"] = 154
    p6_line["position"]["height"] = 146
    save_v(P6_ID, p6_line)

    p6_persist = load_v(P6_ID, "d7100000000000000004")
    p6_persist["position"]["y"] = 154
    p6_persist["position"]["height"] = 28
    save_v(P6_ID, p6_persist)

    # Clarify INT-only fixed cohort card titles (R3 A8)
    for v_id, new_title in (
        ("d7100000000000000002", "INT · April 2018"),
        ("d7100000000000000003", "INT · Other 20 mo"),
    ):
        vv = load_v(P6_ID, v_id)
        vv["position"]["y"] = 186
        vv["position"]["height"] = 114
        vv["visual"]["visualContainerObjects"]["title"][0]["properties"]["text"] = S(new_title)
        save_v(P6_ID, vv)

    # Row 3: y=308..506 (h=198 -> +33px taller so Merchant ranking shows all Top 5 without scrolling!)
    p6_merch = load_v(P6_ID, "f01b14fb7e8d5ea897c2")
    p6_merch["position"]["y"] = 308
    p6_merch["position"]["height"] = 198
    cat_ax = p6_merch["visual"].setdefault("objects", {}).get("categoryAxis")
    if cat_ax:
        cat_ax[0].setdefault("properties", {})["fontSize"] = L("8.5D")
    save_v(P6_ID, p6_merch)

    p6_detail = load_v(P6_ID, "036a51b3fe51844b9572")
    p6_detail["position"]["y"] = 308
    p6_detail["position"]["height"] = 198
    save_v(P6_ID, p6_detail)

    # Row 4: y=516..704 (h=188) — widen US cities (CITY 96D -> 138D, zero truncation!)
    p6_states = load_v(P6_ID, "9965ad688e0f971925aa")
    p6_states["position"].update({"x": 12, "y": 516, "width": 234, "height": 188})
    save_v(P6_ID, p6_states)

    p6_cities = load_v(P6_ID, "56f9d5c2949fb3eb01cd")
    p6_cities["position"].update({"x": 256, "y": 516, "width": 464, "height": 188})
    width_map = {
        "TRANSACTIONS.STATE": "38D",
        "TRANSACTIONS.CITY": "138D",
        "TRANSACTIONS.ScatterNumberTransactions": "46D",
        "P7.USPostingPercent": "62D",
        "TRANSACTIONS.Scattersumamount": "84D",
        "P7.USNetPercent": "62D",
    }
    for cw in p6_cities["visual"].get("objects", {}).get("columnWidth", []):
        meta = cw.get("selector", {}).get("metadata")
        if meta in width_map:
            cw["properties"]["value"] = L(width_map[meta])
    save_v(P6_ID, p6_cities)

    p6_donut = load_v(P6_ID, "5680f254ae4830677b92")
    p6_donut["position"].update({"x": 730, "y": 516, "width": 246, "height": 188})
    save_v(P6_ID, p6_donut)

    # --- 6. Problem 7 Dashboard 2 (R3 A3 + ← Home) ---
    p7_hdr = load_v(P7_ID, "ba216c0015473a0eebe2")
    p7_hdr["position"]["width"] = 552
    save_v(P7_ID, p7_hdr)
    save_v(P7_ID, make_home_btn("p7-home-btn", 572, 7, 78, 28))

    # Enable data labels on Charges and credits (USD) so thin negative credit bars are readable!
    p7_bar = load_v(P7_ID, "fd1df87431f5927e0b2b")
    p7_bar["visual"].setdefault("objects", {})["labels"] = [
        {
            "properties": {
                "show": L("true"),
                "labelDisplayUnits": L("1D"),
                "labelPrecision": L("0L"),
                "fontSize": L("8.5D"),
                "fontFamily": S("Arial"),
                "color": solid(NAVY),
            }
        }
    ]
    save_v(P7_ID, p7_bar)

    # --- 7. Review queue (Page 8): ← Home + ← Back buttons ---
    p8_hdr = load_v(P8_ID, "f307851d784230a752a5")
    p8_hdr["position"]["width"] = 452
    save_v(P8_ID, p8_hdr)
    save_v(P8_ID, make_home_btn("p8-home-btn", 472, 7, 76, 28))
    p8_back = upgrade_action_button(
        clone_visual(templates["button"], "p8-back-btn", 556, 7, 79, 28),
        label="← Back", style="teal", mode="Back",
        tooltip_body="Return to the page you came from (e.g. Problems 1-7 or Tax/FY19 audit).",
    )
    save_v(P8_ID, p8_back)

    # --- 8. Case evidence (Page 9, hidden drillthrough): ← Home button ---
    save_v(P9_ID, make_home_btn("p9-home-btn", 714, 7, 85, 28))


def normalize_all_tab_orders(entries: dict[str, bytes]) -> None:
    """Guarantee unique z and tabOrder across every visual on every page."""
    pages_meta = json.loads(entries[f"{PAGES_DIR}pages.json"].decode("utf-8-sig"))
    for pid in pages_meta["pageOrder"]:
        vkeys = sorted(
            n for n in entries
            if n.startswith(f"{PAGES_DIR}{pid}/visuals/") and n.endswith("/visual.json")
        )
        loaded = [(k, json.loads(entries[k].decode("utf-8-sig"))) for k in vkeys]
        loaded.sort(key=lambda item: (item[1]["position"]["y"], item[1]["position"]["x"], item[0]))
        for idx, (k, v) in enumerate(loaded):
            v["position"]["z"] = idx * 1000
            v["position"]["tabOrder"] = idx * 1000
            entries[k] = serial(v)


def assign_and_store_page(entries: dict[str, bytes], pid: str, page: dict, visuals: dict[str, dict]) -> None:
    entries[f"{PAGES_DIR}{pid}/page.json"] = serial(page)
    for vid_key, v in visuals.items():
        entries[f"{PAGES_DIR}{pid}/visuals/{vid_key}/visual.json"] = serial(v)


def write_pbix(entries: dict[str, bytes], out_path: Path) -> str:
    with ZipFile(out_path, "w", ZIP_DEFLATED) as zout:
        for name, data in entries.items():
            zi = ZipInfo(name, (2026, 12, 9, 2, 0, 0))
            zi.compress_type = ZIP_DEFLATED
            zout.writestr(zi, data)
    return hashlib.sha256(out_path.read_bytes()).hexdigest()


def main() -> None:
    actual_sha = hashlib.sha256(SOURCE_PBIX.read_bytes()).hexdigest()
    assert actual_sha == EXPECTED_SOURCE_SHA, f"Source SHA mismatch: {actual_sha}"

    with ZipFile(SOURCE_PBIX) as zf:
        entries = {n: zf.read(n) for n in zf.namelist()}

    templates = {
        "page": json.loads(entries[f"{PAGES_DIR}{P6_ID}/page.json"].decode("utf-8-sig")),
        "button": json.loads(entries[f"{PAGES_DIR}{P6_ID}/visuals/f12da10f9dfe568bf37e/visual.json"].decode("utf-8-sig")),
        "card": json.loads(entries[f"{PAGES_DIR}{P6_ID}/visuals/8fe262fd2ec15b63972e/visual.json"].decode("utf-8-sig")),
        "bar": json.loads(entries[f"{PAGES_DIR}{P6_ID}/visuals/f01b14fb7e8d5ea897c2/visual.json"].decode("utf-8-sig")),
        "table": json.loads(entries[f"{PAGES_DIR}{P6_ID}/visuals/036a51b3fe51844b9572/visual.json"].decode("utf-8-sig")),
        "title": json.loads(entries[f"{PAGES_DIR}{P6_ID}/visuals/34264be35e46044b1911/visual.json"].decode("utf-8-sig")),
    }

    # 1. Apply R3 visual polish + ← Home buttons across baseline Pages 0-9
    apply_r3_polish_and_home_buttons(entries, templates)

    # 2. Build Home · Navigation executive portal page
    home_page, home_vs = build_home_portal_page(templates)
    assign_and_store_page(entries, P_HOME_ID, home_page, home_vs)

    # 3. Build innovation Pages 10 & 11 with ← Home & English 'Total' labels
    innov_pages = build_innovation_pages_with_home(templates)
    for pid, (pg, vs) in innov_pages.items():
        assign_and_store_page(entries, pid, pg, vs)

    # 4. Set clean final tab order & activePageName = Home · Navigation
    pages_meta = json.loads(entries[f"{PAGES_DIR}pages.json"].decode("utf-8-sig"))
    pages_meta["pageOrder"] = FINAL_PAGE_ORDER
    pages_meta["activePageName"] = P_HOME_ID
    entries[f"{PAGES_DIR}pages.json"] = serial(pages_meta)

    # 5. Enforce unique z & tabOrder on all 13 pages
    normalize_all_tab_orders(entries)

    sha_out = write_pbix(entries, OUT_PBIX)
    print(f"[EXECUTIVE PORTAL] {OUT_PBIX.name} | {OUT_PBIX.stat().st_size:,} bytes | SHA-256={sha_out}")


if __name__ == "__main__":
    main()
