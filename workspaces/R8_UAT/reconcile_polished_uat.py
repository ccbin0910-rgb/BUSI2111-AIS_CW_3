import csv
import json
import zipfile
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

R8_DIR = Path(__file__).resolve().parent
XLSX_PATH = R8_DIR / "local_inputs" / "Reconciliation_Workbook.xlsx"
EV_DIR = R8_DIR / "Evidence"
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
    return Decimal(val.replace(",", "").replace("$", "").replace("\u00a0", "").strip())


def norm_cat(val: str) -> str:
    return " ".join(val.replace("\u00a0", " ").split())


def main() -> None:
    wb_p23 = parse_xlsx_sheet(XLSX_PATH, "P2-P3 Categories")
    h_idx = next(i for i, r in enumerate(wb_p23) if r and r[0] == "CATEGORY")
    m2 = {}
    for r in wb_p23[h_idx + 1 :]:
        if not r or not r[0] or r[0].upper() == "TOTAL":
            continue
        m2[norm_cat(r[0])] = {
            "tx": int(Decimal(r[1])),
            "amt": to_dec(r[2]).quantize(Decimal("0.01")),
            "avg": to_dec(r[4]).quantize(Decimal("0.01")),
        }
    assert len(m2) == 220, f"Expected 220 M2 rows, got {len(m2)}"

    # Reconcile P2 full 220
    p2_rows = list(csv.reader((EV_DIR / "After_UAT_P2_Full.csv").open("r", encoding="utf-8-sig")))
    p2_cats = {}
    p2_total = None
    for r in p2_rows:
        if r[0].strip() in ("总计", "Total"):
            p2_total = to_dec(r[1])
        else:
            p2_cats[norm_cat(r[0])] = to_dec(r[1])
    p2_missing = set(m2) - set(p2_cats)
    p2_extra = set(p2_cats) - set(m2)
    p2_mismatches = [
        {"cat": c, "expected": str(m2[c]["amt"]), "actual": str(p2_cats[c])}
        for c in set(m2) & set(p2_cats)
        if m2[c]["amt"] != p2_cats[c]
    ]

    # Reconcile P3 full 220
    p3_rows = list(csv.reader((EV_DIR / "After_UAT_P3_Full.csv").open("r", encoding="utf-8-sig")))
    p3_cats = {}
    p3_total = None
    for r in p3_rows:
        if r[0].strip() in ("总计", "Total"):
            p3_total = (int(to_dec(r[1])), to_dec(r[2]), to_dec(r[3]))
        else:
            p3_cats[norm_cat(r[0])] = (int(to_dec(r[1])), to_dec(r[2]), to_dec(r[3]))
    p3_missing = set(m2) - set(p3_cats)
    p3_extra = set(p3_cats) - set(m2)
    p3_mismatches = [
        {"cat": c, "expected": m2[c], "actual": p3_cats[c]}
        for c in set(m2) & set(p3_cats)
        if (m2[c]["tx"], m2[c]["amt"], m2[c]["avg"]) != p3_cats[c]
    ]

    # Reconcile P5 10 rows
    wb_p5 = parse_xlsx_sheet(XLSX_PATH, "P5 FY17-18")
    h5 = next(i for i, r in enumerate(wb_p5) if r and r[0] == "EMPID")
    m2_p5 = {}
    for r in wb_p5[h5 + 1 :]:
        if not r or not r[0] or not r[0].isdigit():
            continue
        spent = to_dec(r[2]).quantize(Decimal("0.01"))
        over = to_dec(r[6]).quantize(Decimal("0.01"))
        if spent > Decimal("50000.00"):
            m2_p5[r[0].strip()] = (spent, over)
    p5_rows = list(csv.reader((EV_DIR / "After_UAT_P5.csv").open("r", encoding="utf-8-sig")))
    p5_live = {}
    p5_total = None
    for r in p5_rows:
        if r[0].strip() in ("总计", "Total"):
            p5_total = to_dec(r[1])
        else:
            p5_live[r[0].strip()] = (to_dec(r[1]), to_dec(r[2]))
    p5_mismatches = [
        {"empid": e, "expected": str(m2_p5[e]), "actual": str(p5_live.get(e))}
        for e in m2_p5
        if p5_live.get(e) != m2_p5[e]
    ]

    report = {
        "p2_matched_count": len(p2_cats),
        "p2_missing": sorted(p2_missing),
        "p2_extra": sorted(p2_extra),
        "p2_mismatches": p2_mismatches,
        "p2_total": str(p2_total),
        "p2_total_match": p2_total == Decimal("6876303.63"),
        "p3_matched_count": len(p3_cats),
        "p3_missing": sorted(p3_missing),
        "p3_extra": sorted(p3_extra),
        "p3_mismatches": p3_mismatches,
        "p3_total": [str(x) for x in p3_total] if p3_total else None,
        "p3_total_match": p3_total == (49008, Decimal("6876303.63"), Decimal("140.31")),
        "p5_matched_count": len(p5_live),
        "p5_mismatches": p5_mismatches,
        "p5_total": str(p5_total),
        "p5_total_match": p5_total == Decimal("757000.38"),
    }
    (EV_DIR / "Polished_UAT_Data_Reconciliation.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
