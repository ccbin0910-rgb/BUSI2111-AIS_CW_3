"""Compare M3 Power BI P2/P3 table exports with pinned offline expectations.

This validates CSV contents only; it cannot prove a file was exported from Desktop.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
P2_EXPECTED = HERE / "P2_Expected_Amount_Descending.csv"
P3_EXPECTED = HERE / "P3_Expected_Count_Descending.csv"
FIELDS = ("CATEGORY", "Total Transactions", "Total Amount Spent", "Average Amount per Transaction")


def read_table(path: Path, required: tuple[str, ...]) -> tuple[list[dict[str, str]], str]:
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")
    first_line = text.splitlines()[0]
    delimiter = "\t" if "\t" in first_line else ";" if first_line.count(";") > first_line.count(",") else ","
    reader = csv.DictReader(io.StringIO(text), delimiter=delimiter)
    if reader.fieldnames is None:
        raise ValueError(f"No header: {path}")
    headers = {h.strip(): h for h in reader.fieldnames if h}
    missing = [h for h in required if h not in headers]
    if missing:
        raise ValueError(f"Missing columns in {path.name}: {missing}; actual: {reader.fieldnames}")
    rows = []
    for source in reader:
        row = {key: (source.get(headers[key]) or "").strip() for key in required}
        if row["CATEGORY"].casefold() in {"total", "grand total", "总计", "合计"}:
            continue
        if not any(row.values()):
            continue
        rows.append(row)
    return rows, digest


def number(value: str) -> Decimal:
    clean = value.strip().replace(",", "").replace("$", "").replace("¥", "").replace("￥", "").replace(" ", "")
    if clean.startswith("(") and clean.endswith(")"):
        clean = "-" + clean[1:-1]
    try:
        return Decimal(clean)
    except InvalidOperation as exc:
        raise ValueError(f"Invalid number: {value!r}") from exc


def compare(actual_path: Path, expected_path: Path, page: str) -> dict[str, object]:
    required = ("CATEGORY", "Total Amount Spent") if page == "P2" else FIELDS
    actual, actual_sha = read_table(actual_path, required)
    expected, expected_sha = read_table(expected_path, FIELDS)
    issues: list[str] = []
    expected_by_category = {r["CATEGORY"]: r for r in expected}
    actual_by_category = {r["CATEGORY"]: r for r in actual}
    if len(actual) != 220 or len(actual_by_category) != 220:
        issues.append(f"Expected 220 unique categories, got {len(actual)} rows / {len(actual_by_category)} unique")
    missing = sorted(set(expected_by_category) - set(actual_by_category))
    extra = sorted(set(actual_by_category) - set(expected_by_category))
    if missing:
        issues.append(f"Missing categories: {missing[:5]}")
    if extra:
        issues.append(f"Unexpected categories: {extra[:5]}")
    for category in sorted(set(actual_by_category) & set(expected_by_category)):
        a, e = actual_by_category[category], expected_by_category[category]
        for field in required[1:]:
            actual_value, expected_value = number(a[field]), number(e[field])
            if field == "Average Amount per Transaction":
                exact_average = number(e["Total Amount Spent"]) / number(e["Total Transactions"])
                matches = (
                    abs(actual_value - exact_average) <= Decimal("0.00000001")
                    or actual_value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) == expected_value
                )
            else:
                matches = actual_value == expected_value
            if not matches:
                issues.append(f"{category}: {field} actual={a[field]} expected={e[field]}")
                if len(issues) >= 25:
                    break
        if len(issues) >= 25:
            break
    rank_field = "Total Amount Spent" if page == "P2" else "Total Transactions"
    ranks = [number(row[rank_field]) for row in actual]
    if any(left < right for left, right in zip(ranks, ranks[1:])):
        issues.append(f"{rank_field} is not descending in CSV row order")
    amount_total = sum((number(row["Total Amount Spent"]) for row in actual), Decimal("0"))
    if amount_total != Decimal("6876303.63"):
        issues.append(f"Total amount {amount_total} differs from 6876303.63")
    count_total = None
    if page == "P3":
        count_total = sum(int(number(row["Total Transactions"])) for row in actual)
        if count_total != 49008:
            issues.append(f"Total transactions {count_total} differs from 49008")
    return {
        "page": page,
        "actual_file": str(actual_path),
        "actual_sha256": actual_sha,
        "expected_file": expected_path.name,
        "expected_sha256": expected_sha,
        "rows": len(actual),
        "amount_total": str(amount_total),
        "transaction_total": count_total,
        "issues": issues,
        "status": "PASS_CSV_CONTENTS" if not issues else "FAIL_CSV_CONTENTS",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--p2", type=Path, required=True, help="P2 Desktop table CSV export")
    parser.add_argument("--p3", type=Path, required=True, help="P3 Desktop table CSV export")
    parser.add_argument("--report", type=Path, help="Optional JSON output path")
    args = parser.parse_args()
    checks: list[dict[str, object]] = []
    try:
        checks = [compare(args.p2, P2_EXPECTED, "P2"), compare(args.p3, P3_EXPECTED, "P3")]
        report = {"scope": "CSV contents only; export origin and Desktop visuals require separate screenshots", "checks": checks}
    except (OSError, UnicodeError, ValueError) as exc:
        report = {"scope": "CSV contents only", "error": str(exc), "checks": []}
    serialized = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.write_text(serialized, encoding="utf-8")
    print(serialized)
    return 0 if checks and all(c["status"] == "PASS_CSV_CONTENTS" for c in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
