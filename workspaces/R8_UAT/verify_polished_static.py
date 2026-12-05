#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static PBIR & integrity verification on GroupNo_dataanalytics_Polished_Candidate.pbix."""

import hashlib
import json
import re
import zipfile
from pathlib import Path

R8_DIR = Path(__file__).resolve().parent
ORIG = R8_DIR / "local_inputs" / "GroupNo_dataanalytics_Candidate.pbix"
POLISHED = R8_DIR / "Polished_Candidate" / "GroupNo_dataanalytics_Polished_Candidate.pbix"
OUT_JSON = R8_DIR / "Evidence" / "Polished_UAT_Static_Verification.json"

MAP_VISUAL_TYPES = {"map", "filledMap", "azureMap", "shapeMap", "esriVisual"}
WORD_TOKEN_REGEX = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")


def count_words(text: str) -> int:
    return len(WORD_TOKEN_REGEX.findall(text))


def extract_textbox_text(vj: dict) -> str:
    paras = []
    for item in vj.get("visual", {}).get("objects", {}).get("general", []):
        for p in item.get("properties", {}).get("paragraphs", []):
            line = "".join(tr.get("value", "") for tr in p.get("textRuns", [])).strip()
            if line:
                paras.append(line)
    return "\n".join(paras)


def main() -> None:
    orig_bytes = ORIG.read_bytes()
    pol_bytes = POLISHED.read_bytes()
    pol_sha = hashlib.sha256(pol_bytes).hexdigest()

    with zipfile.ZipFile(ORIG) as zo:
        orig_dm_sha = hashlib.sha256(zo.read("DataModel")).hexdigest()
        orig_p67_visuals = {
            n: zo.read(n)
            for n in zo.namelist()
            if (
                "/pages/ReportSection/" in n
                or "/pages/ReportSectionfc0ac0182030085537c9/" in n
                or "/pages/ReportSectionb4e3653376e3c5a40e23/" in n
            )
            and n.endswith(".json")
        }

    with zipfile.ZipFile(POLISHED) as z:
        names = z.namelist()
        pol_dm_sha = hashlib.sha256(z.read("DataModel")).hexdigest()
        pages_meta = json.loads(z.read("Report/definition/pages/pages.json"))

        p67_unchanged = all(z.read(k) == v for k, v in orig_p67_visuals.items())
        maps = []
        placeholders = []
        page_filters_count = 0
        textboxes_by_page = {}
        pages_summary = []

        for pid in pages_meta["pageOrder"]:
            pj = json.loads(z.read(f"Report/definition/pages/{pid}/page.json"))
            pf = pj.get("filterConfig", {}).get("filters", [])
            page_filters_count += len(pf)
            vcount = 0
            for n in sorted(names):
                if n.startswith(f"Report/definition/pages/{pid}/visuals/") and n.endswith("/visual.json"):
                    vcount += 1
                    vj = json.loads(z.read(n))
                    vtype = vj.get("visual", {}).get("visualType")
                    if vtype in MAP_VISUAL_TYPES:
                        maps.append({"page": pid, "visual": vj.get("name"), "type": vtype})
                    if vtype == "textbox":
                        txt = extract_textbox_text(vj)
                        wc = count_words(txt)
                        textboxes_by_page.setdefault(pj.get("displayName"), []).append(
                            {"visual": vj.get("name"), "words": wc, "preview": txt[:80]}
                        )
                        if "Type your analysis here:" in txt or "Explain your discover" in txt:
                            placeholders.append({"page": pid, "visual": vj.get("name")})
            pages_summary.append(
                {
                    "page_id": pid,
                    "displayName": pj.get("displayName"),
                    "size": f"{pj.get('width')}x{pj.get('height')}",
                    "visuals": vcount,
                }
            )

    out = {
        "polished_pbix_sha256": pol_sha,
        "polished_pbix_bytes": len(pol_bytes),
        "datamodel_sha256": pol_dm_sha,
        "datamodel_identical_to_m7_candidate": orig_dm_sha == pol_dm_sha,
        "p6_p7_json_byte_identical_to_m7_candidate": p67_unchanged,
        "page_count": len(pages_meta["pageOrder"]),
        "activePageName": pages_meta.get("activePageName"),
        "map_visuals": maps,
        "placeholders": placeholders,
        "page_filters_count": page_filters_count,
        "p6_word_count": sum(t["words"] for t in textboxes_by_page.get("Problem 6 Analysis", [])),
        "p7_d1_word_count": sum(t["words"] for t in textboxes_by_page.get("Problem 7 Dashboard 1", [])),
        "p7_d2_word_count": sum(t["words"] for t in textboxes_by_page.get("Problem 7 Dashboard 2", [])),
        "pages": pages_summary,
        "textboxes_by_page": textboxes_by_page,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
