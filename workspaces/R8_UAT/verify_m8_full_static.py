#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static PBIR, filter, map, word-count, and interaction checks for M7 GroupNo_dataanalytics_Candidate.pbix."""

import hashlib
import json
import re
import zipfile
from pathlib import Path

R8_DIR = Path(__file__).resolve().parent
CANDIDATE = R8_DIR / "local_inputs" / "GroupNo_dataanalytics_Candidate.pbix"
OUT_JSON = R8_DIR / "Evidence" / "Full_UAT_Static_Verification.json"

MAP_VISUAL_TYPES = {"map", "filledMap", "azureMap", "shapeMap", "esriVisual"}
WORD_TOKEN_REGEX = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")


def count_words(text: str) -> int:
    return len(WORD_TOKEN_REGEX.findall(text))


def extract_textbox_text(vj: dict) -> str:
    paras = []
    for item in vj.get("visual", {}).get("objects", {}).get("general", []):
        for p in item.get("properties", {}).get("paragraphs", []):
            runs = [tr.get("value", "") for tr in p.get("textRuns", [])]
            line = "".join(runs).strip()
            if line:
                paras.append(line)
    return "\n".join(paras)


def main() -> None:
    raw = CANDIDATE.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()

    with zipfile.ZipFile(CANDIDATE) as z:
        names = z.namelist()
        rep = json.loads(z.read("Report/definition/report.json"))
        pages_meta = json.loads(z.read("Report/definition/pages/pages.json"))

        pages = {}
        for n in sorted(names):
            if "/pages/" in n and n.endswith("/page.json"):
                pj = json.loads(z.read(n))
                pid = pj["name"]
                pages[pid] = {
                    "name": pid,
                    "displayName": pj.get("displayName"),
                    "width": pj.get("width"),
                    "height": pj.get("height"),
                    "page_filters": pj.get("filterConfig", {}).get("filters", []),
                    "visualInteractions": pj.get("visualInteractions", []),
                    "visuals": [],
                }

        maps = []
        placeholders = []
        textboxes = []

        for n in sorted(names):
            if "/visuals/" in n and n.endswith("/visual.json"):
                vj = json.loads(z.read(n))
                pid = n.split("/")[3]
                vtype = vj.get("visual", {}).get("visualType")
                vname = vj.get("name")
                if vtype in MAP_VISUAL_TYPES:
                    maps.append({"page": pid, "visual": vname, "type": vtype})
                txt = extract_textbox_text(vj) if vtype == "textbox" else ""
                if txt:
                    wc = count_words(txt)
                    textboxes.append(
                        {
                            "page": pid,
                            "page_name": pages.get(pid, {}).get("displayName"),
                            "visual": vname,
                            "word_count": wc,
                            "text": txt,
                        }
                    )
                    if "Type your analysis here:" in txt or "Explain your discover" in txt:
                        placeholders.append({"page": pid, "visual": vname, "text": txt[:80]})
                pages[pid]["visuals"].append(
                    {
                        "name": vname,
                        "visualType": vtype,
                        "position": vj.get("position"),
                        "filterConfig": vj.get("filterConfig", {}),
                        "queryState": vj.get("visual", {}).get("query", {}).get("queryState"),
                        "sortDefinition": vj.get("visual", {}).get("query", {}).get("sortDefinition"),
                    }
                )

    result = {
        "candidate_sha256": sha,
        "expected_sha256": "a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab",
        "sha256_match": sha == "a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab",
        "zip_entries": len(names),
        "activePageName": pages_meta.get("activePageName"),
        "pageOrder": pages_meta.get("pageOrder"),
        "report_filters": rep.get("filterConfig", {}),
        "map_visuals": maps,
        "placeholders_found": placeholders,
        "textboxes": textboxes,
        "pages": pages,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print("SHA match:", result["sha256_match"], sha)
    print("Pages:", len(pages), "| Active:", result["activePageName"])
    print("Map visuals:", len(maps), "| Placeholders:", len(placeholders))
    print("Report filters:", json.dumps(result["report_filters"], ensure_ascii=False))
    for pid in pages_meta.get("pageOrder", []):
        p = pages[pid]
        print(f"  Page {pid} ({p['displayName']}) {p['width']}x{p['height']} | visuals={len(p['visuals'])} | page_filters={len(p['page_filters'])} | interactions={len(p['visualInteractions'])}")
        if p["page_filters"]:
            print("    page_filters:", json.dumps(p["page_filters"], ensure_ascii=False))
        if p["visualInteractions"]:
            print("    visualInteractions:", json.dumps(p["visualInteractions"], ensure_ascii=False))
    for tb in textboxes:
        print(f"  Textbox [{tb['page_name']}] {tb['visual']}: {tb['word_count']} words")


if __name__ == "__main__":
    main()
