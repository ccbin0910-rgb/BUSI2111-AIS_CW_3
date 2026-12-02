"""Build reproducible M3 P2/P3 expected tables from M1's pinned Git blob."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

SOURCE_COMMIT = "b910c966ace096a7b970737e1e0260100275e9d3"
SOURCE_PATH = "workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv"
SOURCE_SHA256 = "d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56"
SUMMARY_PATH = "workspaces/R1_Baseline/Baseline_Summary_Exports/02_Category_Summary.csv"
OUTPUT_DIR = Path(__file__).resolve().parent
CENT = Decimal("0.01")


def main() -> None:
    repo = OUTPUT_DIR.parents[1]
    raw = subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{SOURCE_PATH}"], cwd=repo)
    actual_hash = hashlib.sha256(raw).hexdigest()
    if actual_hash != SOURCE_SHA256:
        raise ValueError(f"M1 source SHA-256 mismatch: {actual_hash}")

    grouped: dict[str, dict[str, object]] = defaultdict(lambda: {"count": 0, "amount": Decimal("0")})
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    for row in rows:
        category = row["CATEGORY"]
        grouped[category]["count"] += 1
        grouped[category]["amount"] += Decimal(row["AMOUNT"])

    total_count = sum(int(v["count"]) for v in grouped.values())
    cardholders = len({row["EMPID"] for row in rows if row["EMPID"]})
    total_amount = sum((v["amount"] for v in grouped.values()), Decimal("0"))
    assert (total_count, total_amount, len(grouped), cardholders) == (49008, Decimal("6876303.63"), 220, 464)

    summary_raw = subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{SUMMARY_PATH}"], cwd=repo)
    m1_summary = {
        row["CATEGORY"]: (int(row["Transactions"]), Decimal(row["TotalAmount"]))
        for row in csv.DictReader(io.StringIO(summary_raw.decode("utf-8-sig")))
    }
    mismatches = [
        category for category, values in grouped.items()
        if m1_summary.get(category) != (values["count"], values["amount"])
    ]
    if len(m1_summary) != 220 or mismatches:
        raise ValueError(f"M1 category summary mismatch: {len(mismatches)} categories")

    def write_ranked(name: str, order: list[tuple[str, dict[str, object]]]) -> dict[str, object]:
        path = OUTPUT_DIR / name
        with path.open("w", encoding="utf-8-sig", newline="") as output:
            writer = csv.writer(output, lineterminator="\n")
            writer.writerow(["Rank", "CATEGORY", "Total Transactions", "Total Amount Spent", "Average Amount per Transaction"])
            for rank, (category, values) in enumerate(order, 1):
                count, amount = int(values["count"]), values["amount"]
                average = (amount / count).quantize(CENT, rounding=ROUND_HALF_UP)
                writer.writerow([rank, category, count, f"{amount:.2f}", f"{average:.2f}"])
        return {"file": name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "first_five": [k for k, _ in order[:5]]}

    p2 = write_ranked("P2_Expected_Amount_Descending.csv", sorted(grouped.items(), key=lambda kv: (-kv[1]["amount"], kv[0])))
    p3 = write_ranked("P3_Expected_Count_Descending.csv", sorted(grouped.items(), key=lambda kv: (-kv[1]["count"], kv[0])))

    report = {
        "source_commit": SOURCE_COMMIT,
        "source_path": SOURCE_PATH,
        "source_sha256": actual_hash,
        "m1_category_summary_sha256": hashlib.sha256(summary_raw).hexdigest(),
        "m1_category_count_differences": len(mismatches),
        "method": "Python csv plus Decimal on all original AMOUNT values; signed refunds retained; average rounded half-up to cents for display",
        "transaction_rows": len(rows),
        "category_count": len(grouped),
        "total_transactions": total_count,
        "total_cardholders": cardholders,
        "total_amount": f"{total_amount:.2f}",
        "overall_average": f"{(total_amount / total_count).quantize(CENT, rounding=ROUND_HALF_UP):.2f}",
        "p2": p2,
        "p3": p3,
        "desktop_validation": "NOT_RUN",
    }
    report_path = OUTPUT_DIR / "P2_P3_Expected_Verification.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
