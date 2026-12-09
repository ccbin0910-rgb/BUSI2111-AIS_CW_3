#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent 49,008-row audit for R4 (M2 5 Enterprise Features), R5 (Critical Thinking data mining), and R6 (Functional verification)."""

from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

CSV_PATH = Path(r"d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit\_ref_TRANSACTIONS_full.csv")
OUT_JSON = Path(r"d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit\_audit_49008_results.json")


def parse_date(s: str) -> date:
    s = s.strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    # Handle ISO timestamp if present
    if "T" in s or " " in s:
        return datetime.strptime(s.split("T")[0].split(" ")[0], "%Y-%m-%d").date()
    raise ValueError(f"Unparsed date: {s!r}")


def main() -> None:
    rows = []
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        cols = reader.fieldnames
        for r in reader:
            amt = Decimal(r["AMOUNT"].strip())
            tax = Decimal(r["TAX"].strip()) if r["TAX"].strip() else Decimal("0")
            dt = parse_date(r["DATE"])
            rows.append({
                "tid": int(r["TRANSACTION NUMBER (T#)"]),
                "date": dt,
                "empid": int(r["EMPID"]),
                "category": r["CATEGORY"].strip(),
                "merchant": r["MERCHANT"].strip(),
                "city": r["CITY"].strip(),
                "state": r["STATE"].strip(),
                "zip": r["ZIP"].strip(),
                "country": r["COUNTRY"].strip(),
                "amount": amt,
                "tax": tax,
            })

    n = len(rows)
    total_amt = sum(r["amount"] for r in rows)
    total_tax = sum(r["tax"] for r in rows)
    avg_amt = (total_amt / Decimal(n)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    cardholders = len({r["empid"] for r in rows})
    unique_tids = len({r["tid"] for r in rows})
    min_dt = min(r["date"] for r in rows)
    max_dt = max(r["date"] for r in rows)

    # Problem 4: Airlines returns
    air_ret = [r for r in rows if r["category"].upper() == "AIRLINES" and r["amount"] < 0]
    air_by_emp = defaultdict(list)
    for r in air_ret:
        air_by_emp[r["empid"]].append(r)
    p4_qual = {emp: len(lst) for emp, lst in air_by_emp.items() if len(lst) >= 3}

    # Problem 5: FY17-18 (2017-07-01 .. 2018-06-30) > 50,000
    fy1718_emp = defaultdict(Decimal)
    fy1718_cnt = 0
    for r in rows:
        if date(2017, 7, 1) <= r["date"] <= date(2018, 6, 30):
            fy1718_emp[r["empid"]] += r["amount"]
            fy1718_cnt += 1
    p5_over = sorted(
        [(emp, amt, amt - Decimal("50000")) for emp, amt in fy1718_emp.items() if amt > Decimal("50000")],
        key=lambda x: x[2],
        reverse=True,
    )

    # Problem 6: >= 100 transactions categories
    cat_agg = defaultdict(lambda: [0, Decimal("0")])
    for r in rows:
        cat_agg[r["category"]][0] += 1
        cat_agg[r["category"]][1] += r["amount"]
    p6_cats = {k: v for k, v in cat_agg.items() if v[0] >= 100}

    # R4 Independent Audit of M2 5 Features (M6 rules vs overlaps!)
    # Rule A: Positive charges strictly > threshold (check 500..10000 by 500, default 2500)
    above_2500 = {r["tid"] for r in rows if r["amount"] > Decimal("2500")}
    above_2500_emps = {r["empid"] for r in rows if r["amount"] > Decimal("2500")}
    above_2500_usd = sum(r["amount"] for r in rows if r["amount"] > Decimal("2500"))

    # Rule B: Potential duplicates (same empid, date, merchant, identical positive amount, group size >= 2)
    dup_groups = defaultdict(list)
    for r in rows:
        if r["amount"] > 0:
            dup_groups[(r["empid"], r["date"], r["merchant"], r["amount"])].append(r)
    dup_groups_flagged = {k: v for k, v in dup_groups.items() if len(v) >= 2}
    dup_tids = {r["tid"] for lst in dup_groups_flagged.values() for r in lst}

    # Rule C: Credits (amount < 0)
    credit_rows = [r for r in rows if r["amount"] < 0]
    credit_tids = {r["tid"] for r in credit_rows}
    zero_rows = [r for r in rows if r["amount"] == 0]

    # CRITICAL OVERLAP CHECK: Above 2500 vs Potential Duplicates!
    overlap_above_dup = above_2500 & dup_tids
    union_all = above_2500 | dup_tids | credit_tids

    # Check threshold overlaps across ALL thresholds 500..10000
    thresh_summary = []
    for th in range(500, 10500, 500):
        th_d = Decimal(th)
        th_tids = {r["tid"] for r in rows if r["amount"] > th_d}
        ov = th_tids & dup_tids
        thresh_summary.append({
            "threshold": th,
            "charges_above": len(th_tids),
            "employees_above": len({r["empid"] for r in rows if r["amount"] > th_d}),
            "usd_above": str(sum(r["amount"] for r in rows if r["amount"] > th_d)),
            "overlap_with_dups": len(ov),
            "union_distinct": len(th_tids | dup_tids | credit_tids),
            "naive_sum": len(th_tids) + len(dup_tids) + len(credit_tids),
        })

    # Rule C Refund matching (1..365 days prior, same emp+merchant, charge >= abs(credit))
    pos_by_em = defaultdict(list)
    for r in rows:
        if r["amount"] > 0:
            pos_by_em[(r["empid"], r["merchant"])].append(r)
    exact_matches = 0
    covering_matches = 0
    unmatched_credits = 0
    same_day_credit_pairs = 0
    for c in credit_rows:
        need = -c["amount"]
        cands = [
            p for p in pos_by_em[(c["empid"], c["merchant"])]
            if 1 <= (c["date"] - p["date"]).days <= 365 and p["amount"] >= need
        ]
        same_day = [
            p for p in pos_by_em[(c["empid"], c["merchant"])]
            if (c["date"] - p["date"]).days == 0 and p["amount"] >= need
        ]
        if same_day and not cands:
            same_day_credit_pairs += 1
        if cands:
            covering_matches += 1
            best = min(cands, key=lambda p: (p["amount"] - need, (c["date"] - p["date"]).days, p["tid"]))
            if best["amount"] == need:
                exact_matches += 1
        else:
            unmatched_credits += 1

    # ========== R5 DEEP CRITICAL THINKING DATA MINING ==========
    # 1. TAX LEAKAGE & NON-PROFIT TAX EXEMPTION AUDIT (TAX column completely unused in current PBIX!)
    tax_pos_rows = [r for r in rows if r["tax"] > 0]
    tax_neg_rows = [r for r in rows if r["tax"] < 0]
    tax_by_state = defaultdict(lambda: [0, Decimal("0"), Decimal("0")])
    tax_by_cat = defaultdict(lambda: [0, Decimal("0"), Decimal("0")])
    tax_by_merchant = defaultdict(lambda: [0, Decimal("0"), Decimal("0")])
    high_tax_rate = []
    for r in rows:
        if r["tax"] != 0:
            tax_by_state[r["state"]][0] += 1
            tax_by_state[r["state"]][1] += r["tax"]
            tax_by_state[r["state"]][2] += r["amount"]
            tax_by_cat[r["category"]][0] += 1
            tax_by_cat[r["category"]][1] += r["tax"]
            tax_by_cat[r["category"]][2] += r["amount"]
            tax_by_merchant[r["merchant"]][0] += 1
            tax_by_merchant[r["merchant"]][1] += r["tax"]
            tax_by_merchant[r["merchant"]][2] += r["amount"]
        if r["amount"] > 0 and r["tax"] > 0:
            rate = float(r["tax"] / r["amount"])
            if rate > 0.15:
                high_tax_rate.append((r["tid"], str(r["date"]), r["empid"], r["merchant"], r["state"], float(r["amount"]), float(r["tax"]), round(rate * 100, 2)))

    # 2. SPLIT-PURCHASE / STRUCTURING ("SMURFING") DETECTION
    # Same empid + same merchant + same day, multiple positive postings, each <= $2,500, combined > $2,500 (or > $5,000)
    day_em_merch = defaultdict(list)
    for r in rows:
        if r["amount"] > 0:
            day_em_merch[(r["empid"], r["date"], r["merchant"])].append(r)
    split_2500 = []
    split_1000 = []
    for (emp, dt, merch), lst in day_em_merch.items():
        if len(lst) >= 2:
            tot = sum(x["amount"] for x in lst)
            mx = max(x["amount"] for x in lst)
            if mx <= Decimal("2500") and tot > Decimal("2500"):
                split_2500.append((emp, str(dt), merch, len(lst), float(mx), float(tot), [x["tid"] for x in lst]))
            if mx <= Decimal("1000") and tot > Decimal("1000"):
                split_1000.append((emp, str(dt), merch, len(lst), float(mx), float(tot)))
    split_2500.sort(key=lambda x: x[5], reverse=True)

    # Just-below-threshold clustering ($950-$999.99, $2400-$2499.99, $4900-$4999.99)
    band_950_1000 = [r for r in rows if Decimal("950") <= r["amount"] < Decimal("1000")]
    band_1000_1050 = [r for r in rows if Decimal("1000") <= r["amount"] < Decimal("1050")]
    band_2400_2500 = [r for r in rows if Decimal("2400") <= r["amount"] < Decimal("2500")]
    band_2500_2600 = [r for r in rows if Decimal("2500") <= r["amount"] < Decimal("2600")]

    # 3. FY18-19 EARLY-WARNING PACE PROJECTION (Predictive Cap-Breach Control!)
    # FY18-19 observed window: 2018-07-01 .. 2018-11-30 (5 months = 153 days out of 365)
    fy1819_emp = defaultdict(Decimal)
    fy1819_cnt = 0
    for r in rows:
        if date(2018, 7, 1) <= r["date"] <= date(2018, 11, 30):
            fy1819_emp[r["empid"]] += r["amount"]
            fy1819_cnt += 1
    pace_factor = Decimal("12") / Decimal("5")
    fy1819_projected = []
    for emp, ytd in fy1819_emp.items():
        proj = (ytd * pace_factor).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        if proj > Decimal("50000"):
            fy1819_projected.append({
                "empid": emp,
                "fy1819_5m_ytd": float(ytd),
                "projected_12m": float(proj),
                "projected_overspent": float(proj - Decimal("50000")),
                "fy1718_actual": float(fy1718_emp.get(emp, Decimal("0"))),
                "was_fy1718_over": fy1718_emp.get(emp, Decimal("0")) > Decimal("50000"),
            })
    fy1819_projected.sort(key=lambda x: x["projected_12m"], reverse=True)

    # FY17-18 Near-miss cardholders ($40,000 .. $50,000)
    fy1718_nearmiss = sorted(
        [(emp, float(amt)) for emp, amt in fy1718_emp.items() if Decimal("40000") <= amt <= Decimal("50000")],
        key=lambda x: x[1],
        reverse=True,
    )

    # 4. BENFORD'S LAW FIRST-DIGIT ANALYSIS (on all positive AMOUNT > 0)
    benford_expected = {d: math.log10(1 + 1 / d) for d in range(1, 10)}
    digit_counts = Counter()
    pos_count = 0
    for r in rows:
        if r["amount"] > 0:
            s = f"{r['amount']:.2f}".lstrip("0").replace(".", "").lstrip("0")
            if s and s[0] in "123456789":
                digit_counts[int(s[0])] += 1
                pos_count += 1
    benford_table = []
    mad = 0.0
    for d in range(1, 10):
        obs = digit_counts[d] / pos_count
        exp = benford_expected[d]
        diff = obs - exp
        mad += abs(diff)
        benford_table.append({
            "digit": d,
            "count": digit_counts[d],
            "observed_pct": round(obs * 100, 2),
            "expected_pct": round(exp * 100, 2),
            "diff_pp": round(diff * 100, 2),
        })
    mad = round(mad / 9, 5)

    # 5. VENDOR NAME FRAGMENTATION (Amazon, United, American Airlines, Marriott/Hilton/Hyatt, etc.)
    def brand_bucket(m: str) -> str | None:
        u = m.upper()
        if "AMAZON" in u or "AMZN" in u:
            return "AMAZON_FAMILY"
        if "UNITED AIR" in u:
            return "UNITED_AIRLINES_FAMILY"
        if "AMERICAN AIR" in u:
            return "AMERICAN_AIRLINES_FAMILY"
        if "WAL-MART" in u or "WALMART" in u or "WM SUPERCENTER" in u:
            return "WALMART_FAMILY"
        if "HOME DEPOT" in u:
            return "HOME_DEPOT_FAMILY"
        if "LOWE" in u and ("HOME" in u or "LOWES" in u or "LOWE'S" in u):
            return "LOWES_FAMILY"
        if "MARRIOTT" in u or "COURTYARD" in u or "FAIRFIELD" in u or "SPRINGHILL" in u or "RESIDENCE INN" in u:
            return "MARRIOTT_FAMILY"
        if "HILTON" in u or "HAMPTON INN" in u or "EMBASSY SUITES" in u or "DOUBLETREE" in u or "HOMEWOOD" in u:
            return "HILTON_FAMILY"
        return None

    brand_stats = defaultdict(lambda: {"names": set(), "txns": 0, "net": Decimal("0")})
    for r in rows:
        b = brand_bucket(r["merchant"])
        if b:
            brand_stats[b]["names"].add(r["merchant"])
            brand_stats[b]["txns"] += 1
            brand_stats[b]["net"] += r["amount"]
    brand_out = {
        k: {"distinct_statement_names": len(v["names"]), "txns": v["txns"], "net_usd": float(v["net"]), "sample_names": sorted(v["names"])[:6]}
        for k, v in sorted(brand_stats.items(), key=lambda kv: kv[1]["net"], reverse=True)
    }

    # 6. DAY-OF-WEEK POSTING PROFILE & CARDHOLDER PARETO
    dow_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    dow_stats = defaultdict(lambda: [0, Decimal("0")])
    for r in rows:
        dw = dow_names[r["date"].weekday()]
        dow_stats[dw][0] += 1
        dow_stats[dw][1] += r["amount"]

    emp_all = sorted(
        [(emp, float(sum(x["amount"] for x in lst)), len(lst))
         for emp, lst in defaultdict(list, {e: [] for e in {r["empid"] for r in rows}}).items()],
        key=lambda x: x[1],
    )
    emp_totals = defaultdict(Decimal)
    for r in rows:
        emp_totals[r["empid"]] += r["amount"]
    sorted_emps = sorted(emp_totals.items(), key=lambda x: x[1], reverse=True)
    top10_emp_usd = sum(v for _, v in sorted_emps[:10])
    top20_emp_usd = sum(v for _, v in sorted_emps[:20])
    top46_emp_usd = sum(v for _, v in sorted_emps[:46])  # ~top 10% of 464 cardholders

    result = {
        "global": {
            "rows": n,
            "unique_tids": unique_tids,
            "total_amount": str(total_amt),
            "total_tax": str(total_tax),
            "total_with_tax": str(total_amt + total_tax),
            "avg_amount": str(avg_amt),
            "cardholders": cardholders,
            "min_date": str(min_dt),
            "max_date": str(max_dt),
            "zero_amount_rows": len(zero_rows),
        },
        "p4_qualified": p4_qual,
        "p5_over_50k": [(e, str(a), str(o)) for e, a, o in p5_over],
        "p5_fy1718_rows": fy1718_cnt,
        "p5_total_spent_of_over": str(sum(a for _, a, _ in p5_over)),
        "p5_total_overspent": str(sum(o for _, _, o in p5_over)),
        "p6_category_count": len(p6_cats),
        "r4_m2_audit": {
            "above_2500_count": len(above_2500),
            "above_2500_employees": len(above_2500_emps),
            "above_2500_usd": str(above_2500_usd),
            "dup_groups": len(dup_groups_flagged),
            "dup_postings": len(dup_tids),
            "credits_count": len(credit_tids),
            "overlap_above2500_and_dup": len(overlap_above_dup),
            "overlap_above2500_and_dup_tids": sorted(overlap_above_dup)[:20],
            "union_distinct_2500": len(union_all),
            "naive_sum_2500": len(above_2500) + len(dup_tids) + len(credit_tids),
            "refund_covering_matches_1_365d": covering_matches,
            "refund_exact_matches_1_365d": exact_matches,
            "refund_unmatched_1_365d": unmatched_credits,
            "refund_same_day_missed_by_1_365d": same_day_credit_pairs,
            "thresholds": thresh_summary,
        },
        "r5_critical_thinking_discoveries": {
            "tax_audit": {
                "total_tax_usd": str(total_tax),
                "positive_tax_postings": len(tax_pos_rows),
                "negative_tax_postings": len(tax_neg_rows),
                "effective_tax_rate_overall_pct": round(float(total_tax / total_amt) * 100, 3),
                "top_tax_states": sorted(
                    [(st, cnt, float(tx), float(am), round(float(tx / am) * 100, 2) if am else 0)
                     for st, (cnt, tx, am) in tax_by_state.items()],
                    key=lambda x: x[2],
                    reverse=True,
                )[:10],
                "top_tax_categories": sorted(
                    [(c, cnt, float(tx), float(am), round(float(tx / am) * 100, 2) if am else 0)
                     for c, (cnt, tx, am) in tax_by_cat.items()],
                    key=lambda x: x[2],
                    reverse=True,
                )[:10],
                "high_tax_rate_over_15pct_count": len(high_tax_rate),
                "high_tax_rate_samples": sorted(high_tax_rate, key=lambda x: x[7], reverse=True)[:10],
            },
            "split_purchase_structuring": {
                "same_day_same_emp_merchant_each_le2500_sum_gt2500_groups": len(split_2500),
                "same_day_same_emp_merchant_each_le2500_sum_gt2500_total_usd": round(sum(x[5] for x in split_2500), 2),
                "top_split_2500": split_2500[:15],
                "same_day_each_le1000_sum_gt1000_groups": len(split_1000),
                "band_950_to_999": len(band_950_1000),
                "band_1000_to_1049": len(band_1000_1050),
                "band_2400_to_2499": len(band_2400_2500),
                "band_2500_to_2599": len(band_2500_2600),
            },
            "fy1819_early_warning_pace": {
                "fy1819_5m_rows": fy1819_cnt,
                "projected_over_50k_count": len(fy1819_projected),
                "new_entrants_not_over_in_fy1718": sum(1 for x in fy1819_projected if not x["was_fy1718_over"]),
                "projected_list": fy1819_projected,
                "fy1718_nearmiss_40k_50k": fy1718_nearmiss,
            },
            "benford_law": {
                "positive_postings": pos_count,
                "mad": mad,
                "digits": benford_table,
            },
            "vendor_fragmentation": brand_out,
            "day_of_week": {d: {"txns": dow_stats[d][0], "net_usd": float(dow_stats[d][1])} for d in dow_names},
            "cardholder_concentration": {
                "top10_share_pct": round(float(top10_emp_usd / total_amt) * 100, 2),
                "top20_share_pct": round(float(top20_emp_usd / total_amt) * 100, 2),
                "top10pct_46_emps_share_pct": round(float(top46_emp_usd / total_amt) * 100, 2),
            },
        },
    }

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Wrote", OUT_JSON)
    print(f"GLOBAL: rows={n}, net={total_amt}, tax={total_tax}, avg={avg_amt}, emps={cardholders}")
    print(f"P4 qual: {p4_qual} | P5 over50k count={len(p5_over)}, sum_overspent={result['p5_total_overspent']}")
    print(f"R4 OVERLAP CHECK @2500: above={len(above_2500)}, dup={len(dup_tids)}, cred={len(credit_tids)}, overlap_above_dup={len(overlap_above_dup)}, union={len(union_all)}, naive={len(above_2500)+len(dup_tids)+len(credit_tids)}")
    print(f"R4 REFUND: covering={covering_matches}, exact={exact_matches}, unmatched={unmatched_credits}, same_day_missed={same_day_credit_pairs}")
    print(f"R5 TAX: total_tax=${total_tax}, pos_tax_rows={len(tax_pos_rows)}, >15%_rate_rows={len(high_tax_rate)}")
    print(f"R5 SPLITS (each<=2500, sum>2500): {len(split_2500)} groups totaling ${result['r5_critical_thinking_discoveries']['split_purchase_structuring']['same_day_same_emp_merchant_each_le2500_sum_gt2500_total_usd']}")
    print(f"R5 FY18-19 PACE >50k: {len(fy1819_projected)} cardholders ({result['r5_critical_thinking_discoveries']['fy1819_early_warning_pace']['new_entrants_not_over_in_fy1718']} NEW not over in FY17-18!)")
    print(f"R5 BENFORD MAD: {mad}")
    print(f"R5 VENDOR FRAGMENTATION: AMAZON={brand_out.get('AMAZON_FAMILY')}")


if __name__ == "__main__":
    main()
