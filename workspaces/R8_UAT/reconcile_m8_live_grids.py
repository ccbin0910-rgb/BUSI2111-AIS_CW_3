#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reconcile live Power BI Desktop UIA-captured P2 and P3 grids against M2 Reconciliation_Workbook.xlsx."""

import csv
import json
import zipfile
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

R8_DIR = Path(__file__).resolve().parent
XLSX_PATH = R8_DIR / "local_inputs" / "Reconciliation_Workbook.xlsx"
P2_CSV = R8_DIR / "Evidence" / "P2_M8_Live_Grid.csv"
P3_CSV = R8_DIR / "Evidence" / "P3_M8_Live_Grid.csv"
OUT_JSON = R8_DIR / "Evidence" / "M8_Live_Grid_Reconciliation.json"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def parse_xlsx_sheet(xlsx_path: Path, sheet_name: str) -> list[list[str]]:
    with zipfile.ZipFile(xlsx_path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            sst = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in sst.findall(f"{NS}si"):
                texts = [t.text or "" for t in si.iter(f"{NS}t")]
                shared.append("".join(texts))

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
    wb_rows = parse_xlsx_sheet(XLSX_PATH, "P2-P3 Categories")
    # Locate header row
    header_idx = None
    for i, r in enumerate(wb_rows):
        if r and r[0] == "CATEGORY":
            header_idx = i
            break
    if header_idx is None:
        raise RuntimeError(f"Could not find header row in P2-P3 Categories: {wb_rows[:5]}")

    headers = wb_rows[header_idx]
    m2_by_cat = {}
    m2_by_norm = {}
    for r in wb_rows[header_idx + 1 :]:
        if not r or not r[0] or r[0].upper() == "TOTAL":
            continue
        cat = r[0]
        tx = int(Decimal(r[1]))
        amt = to_dec(r[2]).quantize(Decimal("0.01"))
        avg = to_dec(r[4]).quantize(Decimal("0.01"))
        rec = {"raw_cat": cat, "tx": tx, "amt": amt, "avg": avg}
        m2_by_cat[cat] = rec
        m2_by_norm[" ".join(cat.split())] = rec

    # Check P3 (220 categories + total)
    p3_rows = list(csv.reader(P3_CSV.read_text(encoding="utf-8-sig").splitlines()))
    p3_cats = {}
    p3_total = None
    p3_order = []
    for r in p3_rows:
        if r[0] == "总计":
            p3_total = {"tx": int(r[1].replace(",", "")), "amt": to_dec(r[2]), "avg": to_dec(r[3])}
        else:
            cat = " ".join(r[0].split())
            p3_order.append(cat)
            p3_cats[cat] = {"tx": int(r[1].replace(",", "")), "amt": to_dec(r[2]), "avg": to_dec(r[3])}

    p3_missing = sorted(set(m2_by_norm) - set(p3_cats))
    p3_extra = sorted(set(p3_cats) - set(m2_by_norm))
    p3_mismatches = []
    for cat, vals in p3_cats.items():
        if cat in m2_by_norm:
            ref = m2_by_norm[cat]
            if vals["tx"] != ref["tx"] or vals["amt"] != ref["amt"] or vals["avg"] != ref["avg"]:
                p3_mismatches.append({"cat": cat, "desktop": str(vals), "m2": str({k: ref[k] for k in ("tx", "amt", "avg")})})

    # Check P3 descending tx order
    p3_tx_list = [p3_cats[c]["tx"] for c in p3_order]
    p3_sorted_desc = p3_tx_list == sorted(p3_tx_list, reverse=True)

    # Check P2 (captured live rows + total)
    p2_rows = list(csv.reader(P2_CSV.read_text(encoding="utf-8-sig").splitlines()))
    p2_cats = {}
    p2_total = None
    p2_order = []
    for r in p2_rows:
        if r[0] == "总计":
            p2_total = {"amt": to_dec(r[1])}
        else:
            cat = " ".join(r[0].split())
            p2_order.append(cat)
            p2_cats[cat] = {"amt": to_dec(r[1])}

    p2_mismatches = []
    for cat, vals in p2_cats.items():
        if cat in m2_by_norm:
            ref = m2_by_norm[cat]
            if vals["amt"] != ref["amt"]:
                p2_mismatches.append({"cat": cat, "desktop": str(vals), "m2": str(ref["amt"])})
    p2_amt_list = [p2_cats[c]["amt"] for c in p2_order]
    p2_sorted_desc = p2_amt_list == sorted(p2_amt_list, reverse=True)

    summary = {
        "m2_workbook_headers": headers,
        "m2_unique_categories": len(m2_by_cat),
        "p3_live_grid": {
            "categories_captured": len(p3_cats),
            "missing_vs_m2": p3_missing,
            "extra_vs_m2": p3_extra,
            "value_mismatches": p3_mismatches,
            "sorted_descending_by_tx": p3_sorted_desc,
            "total_row": {k: str(v) for k, v in p3_total.items()} if p3_total else None,
            "total_matches_expected": p3_total == {"tx": 49008, "amt": Decimal("6876303.63"), "avg": Decimal("140.31")},
        },
        "p2_live_grid": {
            "categories_captured": len(p2_cats),
            "note": "Top 52 descending categories captured via UIA live grid scroll; remaining middle/tail rows await interactive Export Data CSV on final build.",
            "value_mismatches": p2_mismatches,
            "sorted_descending_by_amt": p2_sorted_desc,
            "total_row": {"amt": str(p2_total["amt"])} if p2_total else None,
            "total_matches_expected": p2_total == {"amt": Decimal("6876303.63")},
        },
    }
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
