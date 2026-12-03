#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static SHA-256 and PBIR inspection helper for M8 UAT on role/M8."""

import hashlib
import json
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
R8_DIR = Path(__file__).resolve().parent
INPUTS_DIR = R8_DIR / "local_inputs"

MAP_VISUAL_TYPES = {"map", "filledMap", "azureMap", "shapeMap", "esriVisual"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_moodle_originals() -> tuple[bool, list[dict]]:
    manifest = json.loads((REPO_ROOT / "source_manifest.json").read_text(encoding="utf-8-sig"))
    entries = []
    if "rubric_attachment" in manifest:
        att = manifest["rubric_attachment"]
        entries.append((f"Assignment_3/{att['name']}", att["bytes"], att["sha256"]))
    for item in manifest.get("files", []):
        entries.append((f"{item['folder']}/{item['name']}", item["bytes"], item["sha256"]))

    all_ok = True
    details = []
    for rel, exp_bytes, exp_sha in entries:
        p = REPO_ROOT / rel
        actual_bytes = p.stat().st_size if p.is_file() else -1
        actual_sha = sha256_file(p) if p.is_file() else ""
        ok = actual_bytes == exp_bytes and actual_sha == exp_sha
        if not ok:
            all_ok = False
        details.append({"path": rel, "ok": ok, "bytes": actual_bytes})
    return all_ok, details


def inspect_pbix(pbix_path: Path) -> dict:
    with zipfile.ZipFile(pbix_path) as z:
        names = z.namelist()
        dm_bytes = z.read("DataModel") if "DataModel" in names else b""
        rep = json.loads(z.read("Report/definition/report.json"))
        pages_meta = json.loads(z.read("Report/definition/pages/pages.json"))

        pages = []
        map_visuals = []
        p1_p3_visuals = []

        for n in sorted(names):
            if "/pages/" in n and n.endswith("/page.json"):
                pj = json.loads(z.read(n))
                pages.append(
                    {
                        "name": pj.get("name"),
                        "displayName": pj.get("displayName"),
                        "width": pj.get("width"),
                        "height": pj.get("height"),
                        "filters": pj.get("filterConfig", {}).get("filters", []),
                    }
                )
            elif "/visuals/" in n and n.endswith("/visual.json"):
                vj = json.loads(z.read(n))
                vtype = vj.get("visual", {}).get("visualType")
                parts = n.split("/")
                page_id = parts[3] if len(parts) > 3 else ""
                if vtype in MAP_VISUAL_TYPES:
                    map_visuals.append({"page_id": page_id, "visual": vj.get("name"), "type": vtype})
                if page_id in {
                    "ReportSection318396ad0b4c5ab0601c",
                    "ReportSection9f2f9ac016db2cc6dc54",
                    "ReportSection51f316bc965552e94039",
                }:
                    p1_p3_visuals.append(
                        {
                            "page_id": page_id,
                            "name": vj.get("name"),
                            "visualType": vtype,
                            "position": vj.get("position"),
                            "queryState": vj.get("visual", {}).get("query", {}).get("queryState"),
                            "sortDefinition": vj.get("visual", {}).get("query", {}).get("sortDefinition"),
                            "filterConfig": vj.get("filterConfig", {}),
                            "objects": vj.get("visual", {}).get("objects", {}),
                        }
                    )

    return {
        "sha256": sha256_file(pbix_path),
        "zip_entries": len(names),
        "datamodel_bytes": len(dm_bytes),
        "datamodel_sha256": hashlib.sha256(dm_bytes).hexdigest(),
        "page_order": pages_meta.get("pageOrder"),
        "active_page": pages_meta.get("activePageName"),
        "report_filters": rep.get("filterConfig", {}),
        "pages": pages,
        "map_visuals": map_visuals,
        "p1_p3_visuals": p1_p3_visuals,
    }


def main() -> None:
    moodle_ok, moodle_details = check_moodle_originals()
    v0_path = INPUTS_DIR / "v0_Baseline_Inspected.pbix"
    v1_path = INPUTS_DIR / "v1_M7_P1_P3_Integrated_Candidate.pbix"
    xlsx_path = INPUTS_DIR / "Reconciliation_Workbook.xlsx"

    v0_info = inspect_pbix(v0_path)
    v1_info = inspect_pbix(v1_path)

    with zipfile.ZipFile(v0_path) as z0, zipfile.ZipFile(v1_path) as z1:
        p4_p7_ids = (
            "a8ac3e1d117ee81d99db",
            "afcc67324b54f02c88ad",
            "ReportSection/",
            "ReportSectionfc0ac0182030085537c9",
            "ReportSectionb4e3653376e3c5a40e23",
        )
        p4_p7_diffs = []
        for n in sorted(set(z0.namelist()) | set(z1.namelist())):
            if any(pid in n for pid in p4_p7_ids):
                b0 = z0.read(n) if n in z0.namelist() else None
                b1 = z1.read(n) if n in z1.namelist() else None
                if b0 != b1:
                    p4_p7_diffs.append(n)

    result = {
        "moodle_originals_all_match": moodle_ok,
        "moodle_originals_count": len(moodle_details),
        "inputs_sha256": {
            "v0_Baseline_Inspected.pbix": v0_info["sha256"],
            "v1_M7_P1_P3_Integrated_Candidate.pbix": v1_info["sha256"],
            "Reconciliation_Workbook.xlsx": sha256_file(xlsx_path),
        },
        "v0_baseline": v0_info,
        "v1_m7_p1_p3": v1_info,
        "v1_p4_p7_byte_identical_to_v0": len(p4_p7_diffs) == 0,
        "v1_p4_p7_diffs": p4_p7_diffs,
    }

    out_path = R8_DIR / "M8_Static_Verification.json"
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Moodle originals: {moodle_ok} ({len(moodle_details)} files)")
    print(f"v0 SHA-256: {v0_info['sha256']} | maps={len(v0_info['map_visuals'])} | pages={len(v0_info['pages'])}")
    print(f"v1 SHA-256: {v1_info['sha256']} | maps={len(v1_info['map_visuals'])} | pages={len(v1_info['pages'])}")
    print(f"v1 activePageName: {v1_info['active_page']} (Problem 1)")
    print(f"v1 P4-P7 byte-identical to v0: {result['v1_p4_p7_byte_identical_to_v0']}")
    print(f"Reconciliation_Workbook.xlsx SHA-256: {result['inputs_sha256']['Reconciliation_Workbook.xlsx']}")
    for v in v1_info["p1_p3_visuals"]:
        print(f"  - {v['page_id']} / {v['name']} ({v['visualType']})")
        print(f"    queryState: {json.dumps(v['queryState'], ensure_ascii=False)}")
        print(f"    sortDefinition: {json.dumps(v['sortDefinition'], ensure_ascii=False)}")
        print(f"    filterConfig: {json.dumps(v['filterConfig'], ensure_ascii=False)}")


if __name__ == "__main__":
    main()
