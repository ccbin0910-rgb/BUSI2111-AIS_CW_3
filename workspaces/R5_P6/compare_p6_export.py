#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare a Power BI Problem 6 scatter export with the expected 70-category table.

The comparator deliberately does not assume the export has the same columns,
order, encoding, delimiter, row count or number formatting as the expected CSV.
It detects the category column and the metric columns from the data, normalizes
numbers, drops Total rows, and supports both summarized (one row per category)
and underlying/detail (multiple rows per category) exports.

Usage:
    python -X utf8 workspaces/R5_P6/compare_p6_export.py <export.csv>
    python -X utf8 workspaces/R5_P6/compare_p6_export.py --self-test
"""

from __future__ import annotations

import argparse
import codecs
import csv
import difflib
import io
import re
import sys
import tempfile
from pathlib import Path

DEFAULT_EXPECTED = Path(__file__).resolve().parent / "P6_Scatter_Expected_70.csv"
TOLERANCE = 0.011  # cents; allows two-decimal display rounding
FUZZY_CATEGORY_RATIO = 0.95

TOTAL_LABELS = {
    "total",
    "totals",
    "grandtotal",
    "grandtotals",
    "sum",
    "overalltotal",
    "合计",
    "总计",
    "小计",
}

ENCODINGS = ("utf-8-sig", "utf-16", "utf-16-le", "utf-16-be", "gb18030", "utf-8", "latin-1")


# ---------------------------------------------------------------------------
# Reading / parsing
# ---------------------------------------------------------------------------

def decode_bytes(data: bytes) -> tuple[str, str]:
    """Decode an unknown text export; return (text, encoding)."""
    if data.startswith(codecs.BOM_UTF16_LE) or data.startswith(codecs.BOM_UTF16_BE):
        order = ("utf-16", "utf-16-le", "utf-16-be")
    else:
        order = ENCODINGS
    for encoding in order:
        try:
            text = data.decode(encoding)
        except (UnicodeDecodeError, LookupError):
            continue
        if "\x00" not in text:
            return text, encoding
    return data.decode("utf-8", errors="replace"), "utf-8(replace)"


def detect_delimiter(text: str) -> str:
    """Detect a common delimiter from the first non-empty lines."""
    sample_lines = [line for line in text.splitlines()[:30] if line.strip()]
    sample = "\n".join(sample_lines)
    if sample:
        try:
            return csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
        except csv.Error:
            pass
    first = sample_lines[0] if sample_lines else ""
    counts = {d: first.count(d) for d in (",", ";", "\t", "|")}
    return max(counts, key=counts.get) if any(counts.values()) else ","


def parse_table(path: Path) -> tuple[list[str], list[list[str]], str, str]:
    """Parse a CSV/TSV-like file with unknown encoding and delimiter."""
    text, encoding = decode_bytes(path.read_bytes())
    delimiter = detect_delimiter(text)
    raw_rows = list(csv.reader(io.StringIO(text), delimiter=delimiter))

    header_index = 0
    for index, row in enumerate(raw_rows[:20]):
        if sum(1 for cell in row if str(cell).strip()) >= 2:
            header_index = index
            break

    header = [str(cell).strip().strip('"') for cell in raw_rows[header_index]]
    seen: dict[str, int] = {}
    unique_header: list[str] = []
    for name in header:
        base = name or f"column_{len(unique_header) + 1}"
        count = seen.get(base, 0) + 1
        seen[base] = count
        unique_header.append(base if count == 1 else f"{base}_{count}")

    rows: list[list[str]] = []
    for row in raw_rows[header_index + 1:]:
        if not any(str(cell).strip() for cell in row):
            continue
        if len(row) < len(unique_header):
            row = row + [""] * (len(unique_header) - len(row))
        rows.append([str(cell).strip().strip('"') for cell in row[: len(unique_header)]])
    return unique_header, rows, encoding, delimiter


def parse_number(value: object) -> float | None:
    """Parse a possibly formatted number; return None for blanks/text."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if not text:
        return None
    lowered = text.casefold()
    if lowered in {"-", "—", "–", "n/a", "na", "null", "none", "nan", "inf", "-inf"}:
        return None

    negative = False
    if text.startswith("(") and text.endswith(")"):
        negative = True
        text = text[1:-1]
    if text.endswith("-"):
        negative = True
        text = text[:-1]

    text = re.sub(r"(?i)\b(usd|eur|gbp|cny|rmb|aud|cad)\b", "", text)
    text = text.replace(" ", "").replace(" ", "")
    text = re.sub(r"[$€£¥%]", "", text)
    text = text.replace(" ", "").replace("'", "")
    if not text:
        return None
    if re.search(r"[A-Za-z]", text) and not re.fullmatch(
        r"[+\-]?\d+(?:\.\d+)?[eE][+\-]?\d+", text
    ):
        return None

    last_comma = text.rfind(",")
    last_dot = text.rfind(".")
    if last_comma >= 0 and last_dot >= 0:
        if last_comma > last_dot:
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif last_comma >= 0:
        parts = text.split(",")
        if len(parts) > 2 or (len(parts) == 2 and len(parts[1]) == 3 and len(parts[0]) >= 1):
            text = text.replace(",", "")
        else:
            text = text.replace(",", ".")
    elif last_dot >= 0 and text.count(".") > 1:
        text = text.replace(".", "")

    text = re.sub(r"[^0-9eE+\-.]", "", text)
    if text.count(".") > 1:
        head, _, tail = text.rpartition(".")
        text = head.replace(".", "") + "." + tail
    try:
        number = float(text)
    except ValueError:
        return None
    return -number if negative else number


def normalize_category(value: str) -> str:
    """Normalize category labels for matching."""
    text = str(value).strip().strip('"').strip("'")
    text = re.sub(r"\s+", " ", text)
    return text.casefold()


def is_total_label(value: str) -> bool:
    return normalize_category(value).replace(" ", "") in TOTAL_LABELS


# ---------------------------------------------------------------------------
# Expected table
# ---------------------------------------------------------------------------

def load_expected(path: Path) -> dict[str, dict[str, object]]:
    headers, rows, _, _ = parse_table(path)
    normalized_headers = {name.casefold(): index for index, name in enumerate(headers)}

    def find(*aliases: str) -> int | None:
        for alias in aliases:
            for name, index in normalized_headers.items():
                if alias in re.sub(r"[^a-z0-9]+", "", name):
                    return index
        return None

    cat_index = find("category", "merchantcategory", "cat")
    count_index = find("transactions", "transactioncount", "numberoftransactions")
    total_index = find("totalamount", "totalamountspent", "sumamount", "totalspend")
    average_index = find("averageamount", "averageamountspent", "avgamount")
    if cat_index is None:
        cat_index = 0
    if count_index is None or total_index is None or average_index is None:
        raise ValueError("Expected CSV must contain Transactions, TotalAmount and AverageAmount columns.")

    expected: dict[str, dict[str, object]] = {}
    for row in rows:
        label = row[cat_index]
        if not label or is_total_label(label):
            continue
        count = parse_number(row[count_index])
        total = parse_number(row[total_index])
        average = parse_number(row[average_index])
        if count is None or total is None or average is None:
            continue
        expected[normalize_category(label)] = {
            "label": label,
            "Transactions": count,
            "TotalAmount": total,
            "AverageAmount": average,
        }
    if not expected:
        raise ValueError("Expected CSV contained no usable data rows.")
    return expected


# ---------------------------------------------------------------------------
# Detection / aggregation
# ---------------------------------------------------------------------------

def detect_category_column(
    headers: list[str], rows: list[list[str]], expected: dict[str, dict[str, object]]
) -> tuple[int, list[str]]:
    """Find the column whose values overlap the expected category labels most."""
    expected_norm = set(expected)
    best_index = -1
    best_score = 0.0
    details: list[str] = []
    for index, header in enumerate(headers):
        values = [
            normalize_category(row[index])
            for row in rows
            if row[index].strip() and not is_total_label(row[index])
        ]
        if not values:
            continue
        unique_values = set(values)
        matched = len(unique_values & expected_norm)
        score = matched / max(1, min(len(unique_values), len(expected_norm)))
        details.append(f"{header!r}: {matched} match(es), score {score:.2f}")
        if score > best_score:
            best_score = score
            best_index = index
    if best_index < 0 or best_score < 0.5:
        raise ValueError(
            "Could not identify the category column. Column scores: " + "; ".join(details)
        )
    return best_index, details


def header_matches_metric(header: str, metric: str) -> bool:
    """Return True when a header name plausibly denotes the requested metric."""
    normalized = re.sub(r"[^a-z0-9]+", "", header.casefold())
    aliases = {
        "count": (
            "transactions",
            "transactioncount",
            "numberoftransactions",
            "scatternumbertransactions",
            "scatternumbertrans",
            "count",
            "quantity",
            "qty",
        ),
        "average": (
            "average",
            "avg",
            "averageamount",
            "averageamountspent",
            "scatteraverageamount",
            "scatterplotavgamount",
            "meanticket",
        ),
        "total": (
            "total",
            "sum",
            "totalamount",
            "totalamountspent",
            "totalspend",
            "scattersumamount",
            "sumamount",
        ),
    }
    return any(alias in normalized for alias in aliases[metric])


def metric_score(
    headers: list[str],
    rows: list[list[str]],
    cat_index: int,
    expected: dict[str, dict[str, object]],
    metric: str,
) -> list[tuple[float, int, str]]:
    """Score each numeric column against one expected metric."""
    key = {"count": "Transactions", "average": "AverageAmount", "total": "TotalAmount"}[metric]
    scores: list[tuple[float, int, str]] = []
    for index, header in enumerate(headers):
        if index == cat_index:
            continue
        matched = 0
        considered = 0
        for row in rows:
            label = normalize_category(row[cat_index])
            if label not in expected:
                continue
            value = parse_number(row[index])
            if value is None:
                continue
            considered += 1
            target = float(expected[label][key])  # type: ignore[arg-type]
            if metric == "count":
                if abs(value - target) <= 1e-6:
                    matched += 1
            elif abs(value - target) <= TOLERANCE:
                matched += 1
        if considered:
            scores.append((matched / considered, index, header))
    return sorted(scores, reverse=True)


def detect_summary_metrics(
    headers: list[str],
    rows: list[list[str]],
    cat_index: int,
    expected: dict[str, dict[str, object]],
) -> dict[str, tuple[int, str] | None]:
    """Detect count/average/total columns by value matching (header names are optional)."""
    detected: dict[str, tuple[int, str] | None] = {}
    for metric in ("count", "average", "total"):
        scores = metric_score(headers, rows, cat_index, expected, metric)
        alias_candidates = [item for item in scores if header_matches_metric(item[2], metric)]
        if alias_candidates:
            score, index, header = alias_candidates[0]
            detected[metric] = (index, header)
            print(
                f"  detected {metric:7s} column by header alias: {header!r} "
                f"(value match {score:.0%}; mismatches are still compared)"
            )
        elif scores and scores[0][0] >= 0.9:
            score, index, header = scores[0]
            detected[metric] = (index, header)
            print(f"  detected {metric:7s} column by value: {header!r} (value match {score:.0%})")
        else:
            detected[metric] = None
            if scores:
                print(f"  no reliable {metric} column (best: {scores[0][2]!r}, {scores[0][0]:.0%})")
    return detected


def aggregate_detail(
    headers: list[str],
    rows: list[list[str]],
    cat_index: int,
    expected: dict[str, dict[str, object]],
) -> dict[str, dict[str, float]]:
    """Aggregate detail rows by category; detect the amount column and count mode."""
    amount_candidates: list[tuple[float, int, str, str]] = []
    for index, header in enumerate(headers):
        if index == cat_index:
            continue
        sums: dict[str, float] = {}
        counts: dict[str, int] = {}
        for row in rows:
            label = normalize_category(row[cat_index])
            if label not in expected:
                continue
            value = parse_number(row[index])
            if value is None:
                continue
            sums[label] = sums.get(label, 0.0) + value
            counts[label] = counts.get(label, 0) + 1
        if not sums:
            continue
        total_matches = 0
        average_matches = 0
        considered = 0
        for label, total in sums.items():
            considered += 1
            if abs(total - float(expected[label]["TotalAmount"])) <= TOLERANCE:  # type: ignore[arg-type]
                total_matches += 1
            if counts[label] and abs(total / counts[label] - float(expected[label]["AverageAmount"])) <= TOLERANCE:  # type: ignore[arg-type]
                average_matches += 1
        score = max(total_matches, average_matches) / considered
        kind = "sum" if total_matches >= average_matches else "average"
        amount_candidates.append((score, index, header, kind))
    amount_candidates.sort(reverse=True)
    if not amount_candidates or amount_candidates[0][0] < 0.9:
        raise ValueError(
            "Detail export detected, but no amount column aggregated to the expected totals/averages."
        )
    _, amount_index, amount_header, amount_kind = amount_candidates[0]
    print(f"  detected detail amount column: {amount_header!r} ({amount_kind} match)")

    # Count mode: row count or distinct transaction-ID count.
    row_counts: dict[str, int] = {}
    for row in rows:
        label = normalize_category(row[cat_index])
        if label in expected:
            row_counts[label] = row_counts.get(label, 0) + 1
    row_score = sum(
        1 for label, count in row_counts.items()
        if abs(count - float(expected[label]["Transactions"])) <= 1e-6  # type: ignore[arg-type]
    ) / max(1, len(row_counts))

    distinct_index = None
    distinct_score = 0.0
    for index, header in enumerate(headers):
        if index in (cat_index, amount_index):
            continue
        values = {normalize_category(row[cat_index]): set() for row in rows}
        for row in rows:
            label = normalize_category(row[cat_index])
            if label in expected and row[index].strip():
                values[label].add(row[index].strip())
        considered = [label for label in values if label in expected]
        if not considered:
            continue
        matches = sum(
            1 for label in considered
            if abs(len(values[label]) - float(expected[label]["Transactions"])) <= 1e-6  # type: ignore[arg-type]
        )
        score = matches / len(considered)
        if score > distinct_score:
            distinct_score = score
            distinct_index = index

    if row_score >= 0.9:
        count_mode = "rows"
        print(f"  detected detail count mode: row count (match {row_score:.0%})")
    elif distinct_index is not None and distinct_score >= 0.9:
        count_mode = "distinct"
        print(f"  detected detail count mode: distinct {headers[distinct_index]!r} (match {distinct_score:.0%})")
    else:
        raise ValueError(
            "Detail export detected, but neither row counts nor a transaction-ID column matched the expected counts."
        )

    totals: dict[str, float] = {}
    counts: dict[str, int] = {}
    distinct_sets: dict[str, set[str]] = {}
    for row in rows:
        label = normalize_category(row[cat_index])
        if label not in expected:
            continue
        value = parse_number(row[amount_index])
        if value is None:
            continue
        totals[label] = totals.get(label, 0.0) + value
        counts[label] = counts.get(label, 0) + 1
        if count_mode == "distinct" and distinct_index is not None:
            token = row[distinct_index].strip()
            if token:
                distinct_sets.setdefault(label, set()).add(token)

    aggregated: dict[str, dict[str, float]] = {}
    for label, total in totals.items():
        count = counts[label] if count_mode == "rows" else len(distinct_sets.get(label, set()))
        if count == 0:
            continue
        aggregated[label] = {
            "Transactions": float(count),
            "TotalAmount": total,
            "AverageAmount": total / count,
        }
    return aggregated


# ---------------------------------------------------------------------------
# Comparison
# ---------------------------------------------------------------------------

def compare_maps(
    expected: dict[str, dict[str, object]],
    actual: dict[str, dict[str, float]],
    metrics: list[str],
) -> tuple[bool, list[str]]:
    """Compare expected and actual maps for the detected metrics."""
    lines: list[str] = []
    missing = sorted(set(expected) - set(actual))
    extra = sorted(set(actual) - set(expected))
    if missing:
        lines.append(f"MISSING {len(missing)} category(ies):")
        lines.extend(f"  - {expected[label]['label']}" for label in missing[:20])
        if len(missing) > 20:
            lines.append(f"  ... and {len(missing) - 20} more")
    if extra:
        lines.append(f"EXTRA {len(extra)} category(ies):")
        lines.extend(f"  + {actual[label].get('label', label)}" for label in extra[:20])
        if len(extra) > 20:
            lines.append(f"  ... and {len(extra) - 20} more")

    diffs: list[str] = []
    compared_categories = sorted(set(expected) & set(actual))
    for label in compared_categories:
        for metric in metrics:
            if metric not in actual[label]:
                diffs.append(f"DIFF {expected[label]['label']} {metric}: missing value in export")
                continue
            expected_value = float(expected[label][metric])  # type: ignore[arg-type]
            actual_value = float(actual[label][metric])
            difference = actual_value - expected_value
            if metric == "Transactions":
                ok = abs(difference) <= 1e-6
                tolerance_text = "exact"
            else:
                ok = abs(difference) <= TOLERANCE
                tolerance_text = f"<= {TOLERANCE}"
            if not ok:
                diffs.append(
                    f"DIFF {expected[label]['label']} {metric}: "
                    f"expected {expected_value:,.4f}, actual {actual_value:,.4f}, "
                    f"difference {difference:+,.4f} ({tolerance_text})"
                )

    if diffs:
        lines.append(f"{len(diffs)} value difference(s):")
        lines.extend(diffs[:40])
        if len(diffs) > 40:
            lines.append(f"  ... and {len(diffs) - 40} more")
    elif not missing and not extra:
        lines.append(
            f"PASS: all {len(expected)} categories match on {', '.join(metrics)} "
            f"(amount tolerance {TOLERANCE})."
        )
    return (not missing and not extra and not diffs), lines


def resolve_category(actual_label: str, expected: dict[str, dict[str, object]]) -> str | None:
    """Exact normalized match, then a conservative fuzzy match."""
    normalized = normalize_category(actual_label)
    if normalized in expected:
        return normalized
    if not normalized:
        return None
    best_label = None
    best_ratio = 0.0
    for candidate in expected:
        ratio = difflib.SequenceMatcher(None, normalized, candidate).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_label = candidate
    if best_ratio >= FUZZY_CATEGORY_RATIO:
        print(f"  fuzzy category match: {actual_label!r} -> {expected[best_label]['label']!r}")
        return best_label
    return None


def run_comparison(
    export_path: Path,
    expected_path: Path = DEFAULT_EXPECTED,
    mode: str = "auto",
) -> tuple[bool, list[str]]:
    """Run one comparison and return (ok, report lines)."""
    lines: list[str] = []
    expected = load_expected(expected_path)
    headers, rows, encoding, delimiter = parse_table(export_path)
    print(f"Export: {export_path}")
    print(f"Encoding: {encoding}; delimiter: {delimiter!r}; columns: {headers}")
    print(f"Rows after cleaning: {len(rows)}; expected categories: {len(expected)}")

    cat_index, details = detect_category_column(headers, rows, expected)
    print(f"Detected category column: {headers[cat_index]!r}")
    for detail in details:
        print(f"  candidate {detail}")

    # Drop blank/Total rows and resolve category labels.
    cleaned: list[list[str]] = []
    for row in rows:
        if not row[cat_index].strip() or is_total_label(row[cat_index]):
            continue
        resolved = resolve_category(row[cat_index], expected)
        if resolved is None:
            cleaned.append(row)
        else:
            row = list(row)
            row[cat_index] = expected[resolved]["label"]  # type: ignore[assignment]
            cleaned.append(row)
    rows = cleaned
    unique_categories = {normalize_category(row[cat_index]) for row in rows}
    has_duplicates = len(rows) > len(unique_categories)

    selected_mode = mode
    if mode == "auto":
        selected_mode = "detail" if has_duplicates else "summary"
    print(f"Mode: {selected_mode} (duplicates={has_duplicates})")

    actual: dict[str, dict[str, float]] = {}
    metrics: list[str] = []
    if selected_mode == "summary":
        seen: set[str] = set()
        for row in rows:
            label = normalize_category(row[cat_index])
            if label in seen:
                raise ValueError(
                    "Summarized export contains duplicate categories. Export summarized data again, "
                    "or pass --mode detail if this is an underlying-data export."
                )
            seen.add(label)
        metric_key = {"Transactions": "count", "AverageAmount": "average", "TotalAmount": "total"}
        detected = detect_summary_metrics(headers, rows, cat_index, expected)
        metrics = [
            m for m in ("Transactions", "AverageAmount", "TotalAmount")
            if detected[metric_key[m]] is not None
        ]
        if not metrics:
            raise ValueError(
                "Could not detect any metric column. Available columns: "
                + ", ".join(headers)
                + ". Export the scatter chart summarized data, or pass --mode detail."
            )
        row_by_label = {normalize_category(row[cat_index]): row for row in rows}
        for label, expected_item in expected.items():
            if label not in row_by_label:
                continue
            row = row_by_label[label]
            actual[label] = {"label": expected_item["label"]}  # type: ignore[assignment]
            for metric in metrics:
                detected_column = detected[metric_key[metric]]
                assert detected_column is not None
                value = parse_number(row[detected_column[0]])
                if value is not None:
                    actual[label][metric] = value
    else:
        aggregated = aggregate_detail(headers, rows, cat_index, expected)
        metrics = ["Transactions", "TotalAmount", "AverageAmount"]
        for label, values in aggregated.items():
            actual[label] = {"label": expected[label]["label"], **values}  # type: ignore[assignment]

    for row in rows:
        label = normalize_category(row[cat_index])
        if label not in expected and label not in actual:
            actual[label] = {"label": row[cat_index]}  # type: ignore[assignment]

    ok, comparison_lines = compare_maps(expected, actual, metrics)
    lines.extend(comparison_lines)
    if not ok:
        lines.append("RESULT: FAIL - review the differences above before embedding the P6 text.")
    else:
        lines.append("RESULT: PASS - Desktop export matches the expected 70-category table.")
    return ok, lines


# ---------------------------------------------------------------------------
# Self-test
# ---------------------------------------------------------------------------

def _write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8-sig", newline="")


def self_test() -> int:
    """Exercise heterogeneous summary/detail exports and a deliberate mismatch."""
    print("=== self-test: heterogeneous summary export ===")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        expected_csv = tmp_path / "expected.csv"
        _write(
            expected_csv,
            "CATEGORY,Transactions,TotalAmount,AverageAmount\n"
            '"ALPHA, ONE",3,100.00,33.333333\n'
            "BETA/TWO,5,250.50,50.10\n"
            "GAMMA THREE,7,700.25,100.035714\n",
        )
        summary = tmp_path / "summary.csv"
        _write(
            summary,
            "Merchant Category,How Many Transactions,Avg Ticket $,Total Spend $,Unused\n"
            "GAMMA THREE,7,$100.04,$700.25,ignore\n"
            "Total,,,\n"
            "BETA/TWO,\"5\",$50.10,$250.50,\n"
            "\"ALPHA, ONE\",3,$33.33,$100.00,\n",
        )
        ok, lines = run_comparison(summary, expected_csv, "auto")
        print("\n".join(lines))
        if not ok:
            print("SELF-TEST FAIL: summary variant should pass")
            return 1

        print("\n=== self-test: deliberate mismatch ===")
        bad = tmp_path / "bad.csv"
        _write(
            bad,
            "Category,Count,Average,Total\n"
            "\"ALPHA, ONE\",3,33.33,100.00\n"
            "BETA/TWO,5,50.10,251.50\n"
            "GAMMA THREE,7,100.04,700.25\n",
        )
        ok_bad, _ = run_comparison(bad, expected_csv, "auto")
        if ok_bad:
            print("SELF-TEST FAIL: mismatch should fail")
            return 1
        print("SELF-TEST PASS: mismatch was detected")

        print("\n=== self-test: detail export with repeated categories ===")
        detail = tmp_path / "detail.csv"
        _write(
            detail,
            "Category,Amount,Txn ID\n"
            "\"ALPHA, ONE\",30.00,A1\n"
            "\"ALPHA, ONE\",30.00,A2\n"
            "\"ALPHA, ONE\",40.00,A3\n"
            "BETA/TWO,50.00,B1\n"
            "BETA/TWO,50.00,B2\n"
            "BETA/TWO,50.00,B3\n"
            "BETA/TWO,50.00,B4\n"
            "BETA/TWO,50.50,B5\n"
            "GAMMA THREE,100.03,G1\n"
            "GAMMA THREE,100.03,G2\n"
            "GAMMA THREE,100.03,G3\n"
            "GAMMA THREE,100.03,G4\n"
            "GAMMA THREE,100.03,G5\n"
            "GAMMA THREE,100.03,G6\n"
            "GAMMA THREE,100.07,G7\n",
        )
        ok_detail, lines = run_comparison(detail, expected_csv, "auto")
        print("\n".join(lines))
        if not ok_detail:
            print("SELF-TEST FAIL: detail variant should pass")
            return 1

    print("\nSELF-TEST PASS: heterogeneous summary, mismatch detection, and detail aggregation.")
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Compare a P6 scatter export with the expected 70-category table.")
    parser.add_argument("export", nargs="?", help="CSV/TSV exported from the P6 scatter visual.")
    parser.add_argument("--expected", default=str(DEFAULT_EXPECTED), help="Expected CSV path.")
    parser.add_argument("--mode", choices=("auto", "summary", "detail"), default="auto")
    parser.add_argument("--self-test", action="store_true", help="Run built-in heterogeneous-export tests.")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if not args.export:
        parser.error("export path is required unless --self-test is used")

    try:
        ok, lines = run_comparison(Path(args.export), Path(args.expected), args.mode)
    except Exception as exc:  # noqa: BLE001 - CLI should report a clear failure
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
