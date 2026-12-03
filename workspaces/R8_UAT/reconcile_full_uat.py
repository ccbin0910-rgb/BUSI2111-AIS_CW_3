#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reconcile live Power BI Desktop UAT captures (P2, P3, P4, P5) against M2 Reconciliation_Workbook.xlsx."""

import csv
import json
import zipfile
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

R8_DIR = Path(__file__).resolve().parent
XLSX_PATH = R8_DIR / "local_inputs" / "Reconciliation_Workbook.xlsx"
EV_DIR = R8_DIR / "Evidence"
OUT_JSON = EV_DIR / "Full_UAT_Data_Reconciliation.json"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def parse_xlsx_sheet(xlsx_path: Path, sheet_name: str) -> list[list[str]]:
    with zipfile.ZipFile(xlsx_path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            sst = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in sst.findall(f"{NS}si"):
                shared.append("".join(t.text or "" for t in si.iter(f"{NS}t")))

        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rid_map = {r.attrib["Id"]: r.attrib["Target"] for r in rels}

        target = None
        for s in wb.findall(f".//{NS}sheet"):
            if s.attrib.get("name") == sheet_name:
                rid = s.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                raw_t = rid_map[rid].lstrip("/")
                target = raw_t if raw_t.startswith("xl/") else f"xl/{raw_t}"
                break
        if not target:
            raise ValueError(f"Sheet not found: {sheet_name}")

        root = ET.fromstring(z.read(target))
        rows = []
        for row_el in root.findall(f".//{NS}sheetData/{NS}row"):
            row_vals = []
            for c in row_el.findall(f"{NS}c"):
                ctype = c.attrib.get("t", "")
                v_el = c.find(f"{NS}v")
                is_el = c.find(f"{NS}is")
                if ctype == "s" and v_el is not None:
                    row_vals.append(shared[int(v_el.text)])
                elif ctype == "inlineStr" and is_el is not None:
                    row_vals.append("".join(t.text or "" for t in is_el.iter(f"{NS}t")))
                elif v_el is not None:
                    row_vals.append(v_el.text or "")
                else:
                    row_vals.append("")
            rows.append(row_vals)
        return rows


def to_dec(val: str) -> Decimal:
    return Decimal(val.replace(",", "").replace("$", "").strip())


def main() -> None:
    # 1. P2-P3 Categories
    wb_p23 = parse_xlsx_sheet(XLSX_PATH, "P2-P3 Categories")
    h_idx = next(i for i, r in enumerate(wb_p23) if r and r[0] == "CATEGORY")
    m2_by_norm = {}
    for r in wb_p23[h_idx + 1 :]:
        if not r or not r[0] or r[0].upper() == "TOTAL":
            continue
        cat = " ".join(r[0].split())
        m2_by_norm[cat] = {
            "tx": int(Decimal(r[1])),
            "amt": to_dec(r[2]).quantize(Decimal("0.01")),
            "avg": to_dec(r[4]).quantize(Decimal("0.01")),
        }

    p3_rows = list(csv.reader((EV_DIR / "Full_UAT_P3_Live.csv").read_text(encoding="utf-8-sig").splitlines()))
    p3_cats = {}
    p3_order = []
    p3_total = None
    for r in p3_rows:
        if r[0] == "总计":
            p3_total = {"tx": int(r[1].replace(",", "")), "amt": to_dec(r[2]), "avg": to_dec(r[3])}
        else:
            c = " ".join(r[0].split())
            p3_order.append(c)
            p3_cats[c] = {"tx": int(r[1].replace(",", "")), "amt": to_dec(r[2]), "avg": to_dec(r[3])}

    p3_mismatches = []
    for c, v in p3_cats.items():
        if c in m2_by_norm and v != m2_by_norm[c]:
            p3_mismatches.append({"cat": c, "desktop": str(v), "m2": str(m2_by_norm[c])})

    p2_rows = list(csv.reader((EV_DIR / "Full_UAT_P2_Top.csv").read_text(encoding="utf-8-sig").splitlines()))
    p2_cats = {}
    p2_order = []
    p2_total = None
    for r in p2_rows:
        if r[0] == "总计":
            p2_total = {"amt": to_dec(r[1])}
        else:
            c = " ".join(r[0].split())
            p2_order.append(c)
            p2_cats[c] = {"amt": to_dec(r[1])}
    p2_mismatches = [
        {"cat": c, "desktop": str(v["amt"]), "m2": str(m2_by_norm[c]["amt"])}
        for c, v in p2_cats.items()
        if c in m2_by_norm and v["amt"] != m2_by_norm[c]["amt"]
    ]

    # 2. P5 FY17-18 Over-limit
    wb_p5 = parse_xlsx_sheet(XLSX_PATH, "P5 FY17-18")
    p5_hdr_idx = next(i for i, r in enumerate(wb_p5) if r and r[0] == "EMPID")
    m2_p5_over = []
    for r in wb_p5[p5_hdr_idx + 1 :]:
        if not r or not r[0] or not r[0].isdigit():
            continue
        emp = r[0].strip()
        spent = to_dec(r[2]).quantize(Decimal("0.01"))
        over = to_dec(r[6]).quantize(Decimal("0.01"))
        if spent > Decimal("50000.00"):
            m2_p5_over.append((emp, spent, over))
    m2_p5_over.sort(key=lambda x: x[2], reverse=True)

    p5_live = list(csv.reader((EV_DIR / "Full_UAT_P5_Live.csv").read_text(encoding="utf-8-sig").splitlines()))
    p5_desktop = []
    p5_total = None
    for r in p5_live:
        if r[0] == "总计":
            p5_total = to_dec(r[1])
        else:
            p5_desktop.append((r[0].strip(), to_dec(r[1]), to_dec(r[2])))

    p5_match = p5_desktop == m2_p5_over
    p5_expected_sum = sum(x[1] for x in m2_p5_over)

    out = {
        "p3_reconciliation": {
            "categories_captured": len(p3_cats),
            "missing_vs_m2": sorted(set(m2_by_norm) - set(p3_cats)),
            "extra_vs_m2": sorted(set(p3_cats) - set(m2_by_norm)),
            "value_mismatches": p3_mismatches,
            "sorted_descending_by_tx": [p3_cats[c]["tx"] for c in p3_order] == sorted([p3_cats[c]["tx"] for c in p3_order], reverse=True),
            "total_matches_expected": p3_total == {"tx": 49008, "amt": Decimal("6876303.63"), "avg": Decimal("140.31")},
        },
        "p2_visible_reconciliation": {
            "top_rows_captured": len(p2_cats),
            "value_mismatches": p2_mismatches,
            "sorted_descending_by_amt": [p2_cats[c]["amt"] for c in p2_order] == sorted([p2_cats[c]["amt"] for c in p2_order], reverse=True),
            "total_matches_expected": p2_total == {"amt": Decimal("6876303.63")},
        },
        "p5_overlimit_reconciliation": {
            "m2_overlimit_count": len(m2_p5_over),
            "desktop_rows_count": len(p5_desktop),
            "exact_row_and_order_match": p5_match,
            "desktop_total_spent": str(p5_total),
            "expected_total_spent": str(p5_expected_sum),
            "total_match": p5_total == p5_expected_sum,
        },
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
