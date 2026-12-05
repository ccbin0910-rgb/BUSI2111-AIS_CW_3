import copy
import hashlib
import json
import os
import zipfile

SRC_PBIX = r"workspaces\R8_UAT\local_inputs\GroupNo_dataanalytics_Candidate.pbix"
OUT_PBIX = r"workspaces\R8_UAT\Polished_Candidate\GroupNo_dataanalytics_Polished_Candidate.pbix"
VISUAL_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.15.0/schema.json"
)


def lit(val: str) -> dict:
    return {"expr": {"Literal": {"Value": val}}}


def make_header_textbox(vid: str, title: str, subtitle: str, tab_order: int = 0) -> dict:
    return {
        "$schema": VISUAL_SCHEMA,
        "name": vid,
        "position": {
            "x": 24,
            "y": 14,
            "z": 1000,
            "height": 48,
            "width": 1232,
            "tabOrder": tab_order,
        },
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": [
                                        {
                                            "value": title,
                                            "textStyle": {
                                                "fontFamily": "Arial",
                                                "fontSize": "18pt",
                                                "fontWeight": "bold",
                                                "color": "#18384A",
                                            },
                                        },
                                        {
                                            "value": f"     |     {subtitle}",
                                            "textStyle": {
                                                "fontFamily": "Arial",
                                                "fontSize": "10.5pt",
                                                "color": "#4C6073",
                                            },
                                        },
                                    ]
                                }
                            ]
                        }
                    }
                ]
            },
            "drillFilterOtherVisuals": True,
        },
    }


def apply_table_style(
    vj: dict,
    pos: dict,
    title_text: str,
    col_widths: list[tuple[str, int]],
    font_size: int = 11,
    row_padding: int = 2,
    title_size: float = 11.5,
) -> dict:
    out = copy.deepcopy(vj)
    out["position"] = pos
    out["visual"]["objects"] = {
        "grid": [
            {
                "properties": {
                    "gridVertical": lit("false"),
                    "gridHorizontal": lit("true"),
                    "rowPadding": lit(f"{row_padding}D"),
                }
            }
        ],
        "columnHeaders": [
            {
                "properties": {
                    "fontColor": {"solid": {"color": lit("'#18384A'")}},
                    "backColor": {"solid": {"color": lit("'#EEF3F9'")}},
                    "fontSize": lit(f"{font_size}D"),
                    "wordWrap": lit("false"),
                    "fontFamily": lit("'Arial'"),
                }
            }
        ],
        "values": [
            {
                "properties": {
                    "fontSize": lit(f"{font_size}D"),
                    "fontColorPrimary": {"solid": {"color": lit("'#172B40'")}},
                    "wordWrap": lit("false"),
                    "fontFamily": lit("'Arial'"),
                }
            }
        ],
        "total": [
            {
                "properties": {
                    "totals": lit("true"),
                    "fontSize": lit(f"{font_size}D"),
                }
            }
        ],
        "columnWidth": [
            {
                "properties": {"value": lit(f"{w}D")},
                "selector": {"metadata": meta},
            }
            for meta, w in col_widths
        ],
    }
    out["visual"]["visualContainerObjects"] = {
        "title": [
            {
                "properties": {
                    "show": lit("true"),
                    "text": lit(f"'{title_text}'"),
                    "fontColor": {"solid": {"color": lit("'#18384A'")}},
                    "background": {"solid": {"color": lit("'#E4EFF1'")}},
                    "fontSize": lit(f"{title_size}D"),
                    "bold": lit("true"),
                    "fontFamily": lit("'Arial'"),
                }
            }
        ]
    }
    return out


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PBIX), exist_ok=True)
    with zipfile.ZipFile(SRC_PBIX, "r") as zin:
        items = [(info, zin.read(info.filename)) for info in zin.infolist()]

    # Track DataModel hash before & after
    dm_before = None
    content_map = {}
    info_map = {}
    for info, data in items:
        info_map[info.filename] = info
        content_map[info.filename] = data
        if info.filename == "DataModel":
            dm_before = hashlib.sha256(data).hexdigest()

    # 1. Page 1: Problem 1 (ReportSection318396ad0b4c5ab0601c)
    p1_id = "ReportSection318396ad0b4c5ab0601c"
    p1_positions = {
        "2f1d33fc1342a67162e5": {"x": 150, "y": 118, "z": 0, "height": 215, "width": 470, "tabOrder": 1},
        "4d07c1b4074d9dbcf6fb": {"x": 660, "y": 118, "z": 1, "height": 215, "width": 470, "tabOrder": 2},
        "8fe45ee39777377a3605": {"x": 150, "y": 365, "z": 2, "height": 215, "width": 470, "tabOrder": 3},
        "90b5c72b2d1e43310775": {"x": 660, "y": 365, "z": 3, "height": 215, "width": 470, "tabOrder": 4},
    }
    for vid, pos in p1_positions.items():
        path = f"Report/definition/pages/{p1_id}/visuals/{vid}/visual.json"
        vj = json.loads(content_map[path].decode("utf-8"))
        vj["position"] = pos
        content_map[path] = json.dumps(vj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    # 2. Page 2: Problem 2 (ReportSection9f2f9ac016db2cc6dc54)
    p2_id = "ReportSection9f2f9ac016db2cc6dc54"
    p2_vpath = f"Report/definition/pages/{p2_id}/visuals/5019f8f82afbce2447a4/visual.json"
    p2_vj = json.loads(content_map[p2_vpath].decode("utf-8"))
    p2_vj = apply_table_style(
        p2_vj,
        pos={"x": 24, "y": 74, "z": 0, "height": 622, "width": 1232, "tabOrder": 1},
        title_text="Category Spend Ranking  |  Sorted by Total Amount Spent (Descending)",
        col_widths=[
            ("TRANSACTIONS.CATEGORY", 905),
            ("TRANSACTIONS.Total Amount Spent", 310),
        ],
        font_size=11,
        row_padding=2,
    )
    content_map[p2_vpath] = json.dumps(p2_vj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    # 3. Page 3: Problem 3 (ReportSection51f316bc965552e94039)
    p3_id = "ReportSection51f316bc965552e94039"
    p3_vpath = f"Report/definition/pages/{p3_id}/visuals/5c2bdf688c27796177b4/visual.json"
    p3_vj = json.loads(content_map[p3_vpath].decode("utf-8"))
    p3_vj = apply_table_style(
        p3_vj,
        pos={"x": 24, "y": 74, "z": 0, "height": 622, "width": 1232, "tabOrder": 1},
        title_text="Category Volume & Value Summary  |  Sorted by Total Transactions (Descending)",
        col_widths=[
            ("TRANSACTIONS.CATEGORY", 576),
            ("TRANSACTIONS.Total Transactions", 190),
            ("TRANSACTIONS.Total Amount Spent", 210),
            ("TRANSACTIONS.Average Amount per Transaction", 240),
        ],
        font_size=11,
        row_padding=2,
    )
    content_map[p3_vpath] = json.dumps(p3_vj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    # 4. Page 4: Problem 4 (a8ac3e1d117ee81d99db)
    p4_id = "a8ac3e1d117ee81d99db"
    p4_left_path = f"Report/definition/pages/{p4_id}/visuals/737e01532b2fd17fa0cd/visual.json"
    p4_left_vj = apply_table_style(
        json.loads(content_map[p4_left_path].decode("utf-8")),
        pos={"x": 24, "y": 74, "z": 0, "height": 622, "width": 340, "tabOrder": 1},
        title_text="Cardholders with Airline Returns",
        col_widths=[
            ("TRANSACTIONS.EMPID", 105),
            ("TRANSACTIONS.Airline Return Transactions", 220),
        ],
        font_size=11,
        row_padding=3,
    )
    content_map[p4_left_path] = json.dumps(p4_left_vj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    p4_right_path = f"Report/definition/pages/{p4_id}/visuals/718ff78ae6dd111907f0/visual.json"
    p4_right_vj = apply_table_style(
        json.loads(content_map[p4_right_path].decode("utf-8")),
        pos={"x": 384, "y": 74, "z": 1, "height": 622, "width": 872, "tabOrder": 2},
        title_text="Airline Refund Transaction Details",
        col_widths=[
            ("TRANSACTIONS.TRANSACTION NUMBER (T#)", 236),
            ("TRANSACTIONS.MERCHANT", 296),
            ("TRANSACTIONS.Refund Amount", 145),
            ("TRANSACTIONS.DATE", 130),
        ],
        font_size=11,
        row_padding=2,
    )
    content_map[p4_right_path] = json.dumps(p4_right_vj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    # 5. Page 5: Problem 5 (afcc67324b54f02c88ad)
    p5_id = "afcc67324b54f02c88ad"
    p5_vpath = f"Report/definition/pages/{p5_id}/visuals/26a29c524825f077042c/visual.json"
    p5_vj = apply_table_style(
        json.loads(content_map[p5_vpath].decode("utf-8")),
        pos={"x": 190, "y": 104, "z": 0, "height": 490, "width": 900, "tabOrder": 1},
        title_text="FY17/18 Overspending Cardholders (Annual Spend Above $50,000 Limit)",
        col_widths=[
            ("TRANSACTIONS.EMPID", 210),
            ("TRANSACTIONS.FY17_18 Total Spent", 325),
            ("TRANSACTIONS.OVERSPENT", 315),
        ],
        font_size=12,
        row_padding=5,
        title_size=12,
    )
    content_map[p5_vpath] = json.dumps(p5_vj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    # New header textboxes on P1-P5 (clean visual hierarchy matching P7)
    new_headers = {
        f"Report/definition/pages/{p1_id}/visuals/p1header000000000001/visual.json": make_header_textbox(
            "p1header000000000001",
            "Overall P-Card Summary",
            "March 2017–November 2018   •   All merchant categories   •   Pre-tax USD",
        ),
        f"Report/definition/pages/{p2_id}/visuals/p2header000000000001/visual.json": make_header_textbox(
            "p2header000000000001",
            "Spend by Merchant Category",
            "220 categories ranked by Total Amount Spent (descending)   •   Pre-tax USD",
        ),
        f"Report/definition/pages/{p3_id}/visuals/p3header000000000001/visual.json": make_header_textbox(
            "p3header000000000001",
            "Category Volume, Total Spend & Average Transaction",
            "220 categories ranked by Total Transactions (descending)   •   Pre-tax USD",
        ),
        f"Report/definition/pages/{p4_id}/visuals/p4header000000000001/visual.json": make_header_textbox(
            "p4header000000000001",
            "Airline Return & Refund Analysis",
            "Cardholders with airline credit/refund postings (Refund Amount < 0)   •   Select an EMPID to filter details",
        ),
        f"Report/definition/pages/{p5_id}/visuals/p5header000000000001/visual.json": make_header_textbox(
            "p5header000000000001",
            "FY17/18 Cardholders Exceeding $50,000 Annual Limit",
            "July 2017–June 2018   •   Filtered to OVERSPENT is not blank   •   Pre-tax USD",
        ),
    }

    # Write output PBIX preserving exact ZipInfo flags/compress_type
    with zipfile.ZipFile(OUT_PBIX, "w") as zout:
        for info, orig_data in items:
            zi = copy.copy(info)
            # Clear SecurityBindings if present? Candidate doesn't have SecurityBindings, or keep as-is
            payload = content_map[info.filename]
            zout.writestr(zi, payload)
        for hpath, hjson in new_headers.items():
            zi = zipfile.ZipInfo(hpath)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, json.dumps(hjson, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))

    # Post-write integrity checks
    with zipfile.ZipFile(OUT_PBIX, "r") as zchk:
        dm_after = hashlib.sha256(zchk.read("DataModel")).hexdigest()
        names = zchk.namelist()
    out_sha = hashlib.sha256(open(OUT_PBIX, "rb").read()).hexdigest()
    print(f"Created: {OUT_PBIX}")
    print(f"Size: {os.path.getsize(OUT_PBIX)} bytes, SHA-256: {out_sha}")
    print(f"DataModel SHA before: {dm_before}")
    print(f"DataModel SHA after : {dm_after}")
    print(f"DataModel IDENTICAL : {dm_before == dm_after}")
    print(f"Total ZIP entries: {len(names)}")


if __name__ == "__main__":
    main()
