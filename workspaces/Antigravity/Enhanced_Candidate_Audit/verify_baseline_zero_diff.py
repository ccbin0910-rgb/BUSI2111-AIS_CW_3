#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprehensive structural, AST, navigation, R3 polish & zero-baseline-drift verifier for all 4 PBIX builds."""

from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path
from zipfile import ZipFile

WORK_DIR = Path(r"d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit")
BASE = WORK_DIR / "GroupNo_dataanalytics_Enhanced_Candidate.pbix"
PAGES_DIR = "Report/definition/pages/"
MAP_TYPES = {"map", "filledMap", "azureMap", "shapeMap", "esriVisual"}
WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
HAN_RE = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_tb_words(vis: dict) -> int:
    chunks = []
    for g in vis.get("objects", {}).get("general", []):
        for p in g.get("properties", {}).get("paragraphs", []):
            chunks.append("".join(r.get("value", "") for r in p.get("textRuns", [])))
    return len(WORD_RE.findall("\n".join(chunks)))


def validate_condition_ast(cond: dict, ctx: str, issues: list[str]) -> None:
    if not isinstance(cond, dict) or len(cond) != 1:
        issues.append(f"Malformed condition node on {ctx}: {cond}")
        return
    op, body = next(iter(cond.items()))
    if op in ("And", "Or"):
        validate_condition_ast(body["Left"], ctx, issues)
        validate_condition_ast(body["Right"], ctx, issues)
    elif op == "Not":
        validate_condition_ast(body["Expression"], ctx, issues)
    elif op == "In":
        for row in body.get("Values", []):
            if not isinstance(row, list) or not row:
                issues.append(f"Empty In.Values row on {ctx}")
                continue
            for cell in row:
                if "Literal" not in cell or "expr" in cell:
                    issues.append(f"Invalid In.Values cell on {ctx}: {cell}")
    elif op == "Comparison":
        if body.get("ComparisonKind") not in (0, 1, 2, 3, 4):
            issues.append(f"Unexpected ComparisonKind on {ctx}: {body.get('ComparisonKind')}")
    else:
        issues.append(f"Unverified SemanticQuery operator '{op}' on {ctx}")


def audit_target(
    target_path: Path,
    *,
    expect_zero_diff_pages_0_9: bool,
    expect_repaired_buttons: bool,
    expect_executive_portal: bool = False,
) -> dict:
    with ZipFile(BASE) as zb, ZipFile(target_path) as zt:
        zip_bad = zt.testzip()
        dup_entries = len(zt.namelist()) != len(set(zt.namelist()))
        base_map = {n: zb.read(n) for n in zb.namelist()}
        targ_map = {n: zt.read(n) for n in zt.namelist()}

    issues: list[str] = []
    if zip_bad is not None:
        issues.append(f"Corrupt ZIP entry: {zip_bad}")
    if dup_entries:
        issues.append("Duplicate ZIP entries detected!")

    # 1. DataModel byte-identical check
    dm_same = sha(base_map["DataModel"]) == sha(targ_map["DataModel"])
    if not dm_same:
        issues.append("DataModel SHA mismatch!")

    # 2. Zero Chinese characters in PBIR definition JSON
    han_hits = []
    for n, data in targ_map.items():
        if n.startswith("Report/definition/") and n.endswith(".json"):
            if HAN_RE.search(data.decode("utf-8-sig")):
                han_hits.append(n)
    if han_hits:
        issues.append(f"Chinese characters inside PBIR JSON: {han_hits}")

    base_meta = json.loads(base_map[f"{PAGES_DIR}pages.json"].decode("utf-8-sig"))
    targ_meta = json.loads(targ_map[f"{PAGES_DIR}pages.json"].decode("utf-8-sig"))
    targ_pages = targ_meta["pageOrder"]
    targ_page_set = set(targ_pages)

    # 3. Baseline semantic & byte-diff checks
    changed_baseline_entries = []
    changed_data_visual_semantics = []
    for n, bdata in base_map.items():
        if not n.startswith(PAGES_DIR) or n == f"{PAGES_DIR}pages.json":
            continue
        if n not in targ_map:
            changed_baseline_entries.append(f"DELETED:{n}")
            continue
        if targ_map[n] != bdata:
            changed_baseline_entries.append(n)
            if n.endswith("/page.json"):
                bp = json.loads(bdata.decode("utf-8-sig"))
                tp = json.loads(targ_map[n].decode("utf-8-sig"))
                if bp.get("filterConfig") != tp.get("filterConfig"):
                    changed_data_visual_semantics.append(f"PAGE_FILTER:{n}")
                if bp.get("visualInteractions") != tp.get("visualInteractions"):
                    changed_data_visual_semantics.append(f"INTERACTIONS:{n}")
            elif n.endswith("/visual.json"):
                bv = json.loads(bdata.decode("utf-8-sig"))
                tv = json.loads(targ_map[n].decode("utf-8-sig"))
                btype = bv.get("visual", {}).get("visualType")
                if btype != "actionButton":
                    if bv.get("visual", {}).get("query") != tv.get("visual", {}).get("query"):
                        changed_data_visual_semantics.append(f"QUERY:{n}")
                    if bv.get("filterConfig") != tv.get("filterConfig"):
                        changed_data_visual_semantics.append(f"FILTER:{n}")
                    if btype == "textbox" and bv.get("visual", {}).get("objects") != tv.get("visual", {}).get("objects"):
                        changed_data_visual_semantics.append(f"TEXT:{n}")

    if expect_zero_diff_pages_0_9 and changed_baseline_entries:
        issues.append(f"Expected 0 diff on Pages 0-9 but found {len(changed_baseline_entries)} changed entries!")
    if changed_data_visual_semantics:
        issues.append(f"Baseline data visual semantics changed: {changed_data_visual_semantics}")

    # 4. Page-by-page structural, AST, overlap, bounds, tabOrder, interaction, button & word checks
    overlaps = []
    oob = []
    maps = []
    button_count = 0
    repaired_buttons_ok = 0
    bad_buttons = []
    page_words = {}
    page_objs = {}
    page_visuals_map = {}

    for pid in targ_pages:
        pj = json.loads(targ_map[f"{PAGES_DIR}{pid}/page.json"].decode("utf-8-sig"))
        page_objs[pid] = pj
        pw, ph = pj.get("width", 1280), pj.get("height", 720)
        dname = pj.get("displayName", pid)
        vfiles = sorted(n for n in targ_map if n.startswith(f"{PAGES_DIR}{pid}/visuals/") and n.endswith("/visual.json"))
        visuals = [json.loads(targ_map[vf].decode("utf-8-sig")) for vf in vfiles]
        page_visuals_map[pid] = {v["name"]: v for v in visuals}

        # Check visualInteractions integrity
        for inter in pj.get("visualInteractions", []):
            if inter["source"] not in page_visuals_map[pid] or inter["target"] not in page_visuals_map[pid]:
                issues.append(f"Broken visualInteraction on {dname}: {inter}")

        tabs = set()
        wc_total = 0
        for v in visuals:
            pos = v.get("position", {})
            x, y, w, h = pos.get("x", 0), pos.get("y", 0), pos.get("width", 0), pos.get("height", 0)
            if not all(math.isfinite(val) for val in (x, y, w, h)) or w <= 0 or h <= 0:
                oob.append((dname, v["name"], "invalid_dims"))
            if x < -0.01 or y < -0.01 or x + w > pw + 0.5 or y + h > ph + 0.5:
                oob.append((dname, v["name"], x, y, w, h))
            if expect_executive_portal:
                to = pos.get("tabOrder")
                if to in tabs:
                    issues.append(f"Duplicate tabOrder={to} on {dname}:{v['name']}")
                tabs.add(to)

            vis = v.get("visual", {})
            fc = v.get("filterConfig")
            if fc:
                fc_str = json.dumps(fc)
                if '"expr"' in fc_str:
                    issues.append(f"Stray 'expr' inside filterConfig on {dname}:{v['name']}")
                if '"Contains"' in fc_str:
                    issues.append(f"Unverified 'Contains' operator inside filterConfig on {dname}:{v['name']}")
                for fspec in fc.get("filters", []):
                    for wh in (fspec.get("filter") or {}).get("Where", []):
                        validate_condition_ast(wh["Condition"], f"{dname}:{v['name']}", issues)

            vtype = vis.get("visualType", "")
            if vtype in MAP_TYPES:
                maps.append((dname, v["name"], vtype))
            if vtype == "textbox":
                wc_total += extract_tb_words(vis)
            if expect_executive_portal and vtype == "tableEx":
                tot = vis.get("objects", {}).get("total", [{}])[0].get("properties", {})
                if tot.get("totals", {}).get("expr", {}).get("Literal", {}).get("Value") == "true":
                    lbl = tot.get("label", {}).get("expr", {}).get("Literal", {}).get("Value")
                    if lbl != "'Total'":
                        issues.append(f"Missing explicit English 'Total' label on {dname}:{v['name']} (got {lbl})")
            if vtype == "actionButton":
                button_count += 1
                vc = vis.get("visualContainerObjects", {})
                vl = vc.get("visualLink", [{}])[0].get("properties", {})
                ltype = vl.get("type", {}).get("expr", {}).get("Literal", {}).get("Value", "").strip("'")
                tip_txt = vl.get("tooltip", {}).get("expr", {}).get("Literal", {}).get("Value", "").strip("'")
                dest = (
                    vl.get("navigationSection", {}).get("expr", {}).get("Literal", {}).get("Value", "").strip("'")
                    or vl.get("drillthroughSection", {}).get("expr", {}).get("Literal", {}).get("Value", "").strip("'")
                )
                if ltype in ("PageNavigation", "Drillthrough") and dest not in targ_page_set:
                    bad_buttons.append((dname, v["name"], f"bad target {dest}"))
                if ltype == "Drillthrough":
                    dp = json.loads(targ_map[f"{PAGES_DIR}{dest}/page.json"].decode("utf-8-sig"))
                    if (dp.get("pageBinding") or {}).get("type") != "Drillthrough":
                        bad_buttons.append((dname, v["name"], f"target {dest} not Drillthrough"))
                vh_show = vc.get("visualHeader", [{}])[0].get("properties", {}).get("show", {}).get("expr", {}).get("Literal", {}).get("Value")
                fill_ids = {it.get("selector", {}).get("id") for it in vis.get("objects", {}).get("fill", []) if it.get("selector")}
                if "ctrl+click" in tip_txt.lower() and vh_show == "false" and {"default", "hover", "selected", "disabled"}.issubset(fill_ids):
                    repaired_buttons_ok += 1
                elif expect_repaired_buttons:
                    bad_buttons.append((dname, v["name"], f"not fully repaired (vh={vh_show}, states={fill_ids})"))
        page_words[dname] = wc_total

        for i in range(len(visuals)):
            for j in range(i + 1, len(visuals)):
                pa, pb = visuals[i]["position"], visuals[j]["position"]
                ix = max(0, min(pa["x"] + pa["width"], pb["x"] + pb["width"]) - max(pa["x"], pb["x"]))
                iy = max(0, min(pa["y"] + pa["height"], pb["y"] + pb["height"]) - max(pa["y"], pb["y"]))
                if ix > 0.5 and iy > 0.5:
                    overlaps.append((dname, visuals[i]["name"], visuals[j]["name"], round(ix, 1), round(iy, 1)))

    # 5. Executive Portal + R3 visual polish contract checks
    portal_checks = {}
    if expect_executive_portal:
        home_id = "ReportSectiona1b2c3d4e5f600000000"
        if targ_meta.get("activePageName") != home_id:
            issues.append(f"activePageName is {targ_meta.get('activePageName')}, expected {home_id}")
        expected_names = [
            "Home · Navigation",
            "Problem 1", "Problem 2", "Problem 3", "Problem 4", "Problem 5",
            "Problem 6 Analysis", "Problem 7 Dashboard 1", "Problem 7 Dashboard 2",
            "Tax & cutoff audit", "FY19 pace & vendor", "Review queue", "Case evidence",
        ]
        actual_names = [page_objs[pid]["displayName"] for pid in targ_pages]
        if actual_names != expected_names:
            issues.append(f"Page order mismatch: {actual_names} != {expected_names}")

        # Verify Home portal links to all 11 visible analytical pages
        home_targets = set()
        for v in page_visuals_map[home_id].values():
            if v["visual"]["visualType"] == "actionButton":
                dest = v["visual"]["visualContainerObjects"]["visualLink"][0]["properties"].get("navigationSection", {}).get("expr", {}).get("Literal", {}).get("Value", "").strip("'")
                home_targets.add(dest)
        expected_11 = set(targ_pages[1:-1])  # all visible pages except Home & hidden Case evidence
        if home_targets != expected_11:
            issues.append(f"Home portal targets mismatch: missing={expected_11 - home_targets}, extra={home_targets - expected_11}")

        # Verify every other page has a ← Home button linking back to home_id
        missing_home_btn = []
        for pid in targ_pages[1:]:
            has_home = False
            for v in page_visuals_map[pid].values():
                if v["visual"]["visualType"] == "actionButton":
                    dest = v["visual"]["visualContainerObjects"]["visualLink"][0]["properties"].get("navigationSection", {}).get("expr", {}).get("Literal", {}).get("Value", "").strip("'")
                    if dest == home_id:
                        has_home = True
                        break
            if not has_home:
                missing_home_btn.append(page_objs[pid]["displayName"])
        if missing_home_btn:
            issues.append(f"Pages missing ← Home button: {missing_home_btn}")

        # Verify R3 specific polish items landed cleanly
        p4_vs = page_visuals_map["a8ac3e1d117ee81d99db"]
        for tid in ("737e01532b2fd17fa0cd", "718ff78ae6dd111907f0"):
            t_val = p4_vs[tid]["visual"]["objects"]["total"][0]["properties"]["totals"]["expr"]["Literal"]["Value"]
            if t_val != "false":
                issues.append(f"P4 table {tid} still has orphan Total enabled")

        p7d1_vs = page_visuals_map["ReportSectionfc0ac0182030085537c9"]
        slider_h = p7d1_vs["9d9c7b422d05fd789ab7"]["position"]["height"]
        merch_h = p7d1_vs["f01b14fb7e8d5ea897c2"]["position"]["height"]
        city_w = next(
            float(cw["properties"]["value"]["expr"]["Literal"]["Value"].rstrip("D"))
            for cw in p7d1_vs["56f9d5c2949fb3eb01cd"]["visual"]["objects"]["columnWidth"]
            if cw["selector"]["metadata"] == "TRANSACTIONS.CITY"
        )
        apr_t = p7d1_vs["d7100000000000000002"]["visual"]["visualContainerObjects"]["title"][0]["properties"]["text"]["expr"]["Literal"]["Value"]
        if slider_h < 100:
            issues.append(f"P7 D1 date slider too short: {slider_h} < 100")
        if merch_h < 195:
            issues.append(f"P7 D1 Merchant ranking height {merch_h} < 195")
        if city_w < 135:
            issues.append(f"P7 D1 US cities CITY width {city_w} < 135")
        if "INT" not in apr_t:
            issues.append(f"P7 D1 fixed cohort title missing INT scope label: {apr_t}")

        p7d2_vs = page_visuals_map["ReportSectionb4e3653376e3c5a40e23"]
        lbl_show = p7d2_vs["fd1df87431f5927e0b2b"]["visual"]["objects"]["labels"][0]["properties"]["show"]["expr"]["Literal"]["Value"]
        if lbl_show != "true":
            issues.append("P7 D2 Charges and credits data labels not enabled")

        portal_checks = {
            "active_page": page_objs[targ_meta["activePageName"]]["displayName"],
            "page_order": actual_names,
            "home_links_covered": len(home_targets),
            "pages_with_home_return": len(targ_pages) - 1 - len(missing_home_btn),
            "p7d1_slider_h": slider_h,
            "p7d1_merchant_h": merch_h,
            "p7d1_city_col_w": city_w,
            "p7d2_credit_labels": lbl_show == "true",
        }

    if overlaps:
        issues.append(f"Overlaps detected: {overlaps}")
    if oob:
        issues.append(f"Out-of-bounds detected: {oob}")
    if maps:
        issues.append(f"Maps detected: {maps}")
    if bad_buttons:
        issues.append(f"Bad buttons: {bad_buttons}")

    p6_words = page_words.get("Problem 6 Analysis", 0)
    p7_4pages_words = sum(
        page_words.get(k, 0)
        for k in ("Problem 7 Dashboard 1", "Problem 7 Dashboard 2", "Review queue", "Case evidence")
    )
    if p6_words > 600 or p7_4pages_words > 600:
        issues.append(f"Word limit exceeded: P6={p6_words}, P7+Review={p7_4pages_words}")

    res = {
        "file": target_path.name,
        "sha256": sha(target_path.read_bytes()),
        "pages": len(targ_pages),
        "data_model_identical": dm_same,
        "baseline_pages_0_9_changed_files": len(changed_baseline_entries),
        "baseline_data_visual_semantic_changes": len(changed_data_visual_semantics),
        "maps": len(maps),
        "overlaps": len(overlaps),
        "out_of_bounds": len(oob),
        "buttons_total": button_count,
        "buttons_fully_repaired": repaired_buttons_ok,
        "p6_words": p6_words,
        "p7_and_review_words": p7_4pages_words,
        "new_pages_words": {k: page_words[k] for k in ("Home · Navigation", "Tax & cutoff audit", "FY19 pace & vendor") if k in page_words},
        "status": "PASS" if not issues else "FAIL",
        "issues": issues,
    }
    if portal_checks:
        res["executive_portal_checks"] = portal_checks
    return res


def main() -> None:
    targets = [
        (WORK_DIR / "GroupNo_dataanalytics_R2_ButtonsFixed.pbix", False, True, False),
        (WORK_DIR / "GroupNo_dataanalytics_R5_BaselineSafe_Innovations.pbix", True, False, False),
        (WORK_DIR / "GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix", False, True, False),
        (WORK_DIR / "GroupNo_dataanalytics_Executive_Portal_Candidate.pbix", False, True, True),
    ]
    reports = []
    for path, zero_diff, rep_btns, exec_portal in targets:
        res = audit_target(
            path,
            expect_zero_diff_pages_0_9=zero_diff,
            expect_repaired_buttons=rep_btns,
            expect_executive_portal=exec_portal,
        )
        reports.append(res)
        print(json.dumps(res, ensure_ascii=False, indent=2))
    (WORK_DIR / "_structural_verification_results.json").write_text(
        json.dumps(reports, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    assert all(r["status"] == "PASS" for r in reports), "One or more builds failed structural verification!"
    print("\nALL 4 PBIX BUILDS PASSED FULL STRUCTURAL, AST, R3 POLISH & ZERO-BASELINE-DRIFT VERIFICATION!")


if __name__ == "__main__":
    main()
