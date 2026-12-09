#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Automated static integrity, link, SQL log, boundary, and PBIX checks for BUSI2111 CW3."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.parse
import zipfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent

MAP_VISUAL_TYPES = {"map", "filledMap", "azureMap", "shapeMap", "esriVisual"}
PLACEHOLDER_TEXTS = {
    "Type your analysis here:",
    "Explain your discover from this dashboard here:",
}
FORBIDDEN_CW1_CW2_REGEX = re.compile(
    r"(?:VBA|Access|十表|10表|两条记录|12\s*[-–]?\s*FK|12个外键|宏|Macro)",
    re.IGNORECASE,
)
WORD_TOKEN_REGEX = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
FENCED_CODE_REGEX = re.compile(r"```[\s\S]*?```|~~~[\s\S]*?~~~")
INLINE_CODE_REGEX = re.compile(r"`[^`\n]+`")
MD_LINK_REGEX = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+(?:\s+[^)\s]+)*)\)")

SKIP_LINK_DIR_PREFIXES = (
    ".git",
    "workspaces/Antigravity/session_archive_",
    "__pycache__",
)
SKIP_LINK_FILES = {
    "reference/CW2_README_source_20261201.md",
}


@dataclass
class CheckResult:
    """Single verification check outcome."""

    name: str
    status: str  # PASS | WARN | FAIL | INFO
    detail: str


def sha256_file(path: Path) -> str:
    """Compute lowercase SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def count_english_words(text: str) -> int:
    """Count word tokens for <= 600 word rubric limit checks."""
    return len(WORD_TOKEN_REGEX.findall(text))


def check_source_manifest(repo_root: Path) -> list[CheckResult]:
    """Verify all 12 Moodle originals match source_manifest.json byte sizes and SHA-256."""
    manifest_path = repo_root / "source_manifest.json"
    if not manifest_path.is_file():
        return [CheckResult("source_manifest", "FAIL", "Missing source_manifest.json")]

    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    entries: list[dict] = []
    if "rubric_attachment" in manifest:
        att = manifest["rubric_attachment"]
        entries.append(
            {
                "rel_path": f"Assignment_3/{att['name']}",
                "bytes": att["bytes"],
                "sha256": att["sha256"],
            }
        )
    for item in manifest.get("files", []):
        entries.append(
            {
                "rel_path": f"{item['folder']}/{item['name']}",
                "bytes": item["bytes"],
                "sha256": item["sha256"],
            }
        )

    mismatches: list[str] = []
    for entry in entries:
        target = repo_root / entry["rel_path"]
        if not target.is_file():
            mismatches.append(f"missing:{entry['rel_path']}")
            continue
        actual_bytes = target.stat().st_size
        actual_sha = sha256_file(target)
        if actual_bytes != entry["bytes"] or actual_sha != entry["sha256"]:
            mismatches.append(
                f"modified:{entry['rel_path']} (bytes={actual_bytes}/{entry['bytes']}, sha={actual_sha[:12]}/{entry['sha256'][:12]})"
            )

    if mismatches:
        return [
            CheckResult(
                "moodle_originals_sha256",
                "FAIL",
                f"{len(mismatches)}/{len(entries)} source file mismatch(es): " + "; ".join(mismatches),
            )
        ]
    return [
        CheckResult(
            "moodle_originals_sha256",
            "PASS",
            f"All {len(entries)} Moodle original files match source_manifest.json SHA-256 and byte size.",
        )
    ]


def check_handoff_logs(repo_root: Path) -> list[CheckResult]:
    """Validate append-only SQL logs in-memory against schema.sql without mutating cache files."""
    handoff_dir = repo_root / "handoff_logs"
    if str(handoff_dir) not in sys.path:
        sys.path.insert(0, str(handoff_dir))
    try:
        import query_logs  # type: ignore

        conn, entries = query_logs.build_db(persist_cache=False)
        row_count = conn.execute("SELECT COUNT(*) FROM agent_handoff_logs").fetchone()[0]
        conn.close()
        return [
            CheckResult(
                "sql_handoff_logs",
                "PASS",
                f"Validated {len(entries)} SQL log file(s) ({row_count} row(s)) against schema.sql.",
            )
        ]
    except Exception as exc:
        return [CheckResult("sql_handoff_logs", "FAIL", f"SQL log check failed: {exc}")]


def iter_repo_markdown_files(repo_root: Path) -> Iterable[Path]:
    """Yield repository markdown files while skipping archived/ignored directories."""
    for path in sorted(repo_root.rglob("*.md")):
        rel = path.relative_to(repo_root).as_posix()
        if any(rel.startswith(prefix) for prefix in SKIP_LINK_DIR_PREFIXES):
            continue
        if rel in SKIP_LINK_FILES:
            continue
        yield path


def extract_relative_links(md_text: str) -> list[str]:
    """Extract non-external relative targets from markdown outside code spans/blocks."""
    cleaned = FENCED_CODE_REGEX.sub("", md_text)
    cleaned = INLINE_CODE_REGEX.sub("", cleaned)
    targets: list[str] = []
    for raw in MD_LINK_REGEX.findall(cleaned):
        target = raw.strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1].strip()
        # Strip optional markdown link title if unbracketed (e.g., path "title")
        if " \"" in target and not Path(target).exists():
            target = target.split(" \"", 1)[0].strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        targets.append(target)
    return targets


def check_markdown_links(repo_root: Path) -> list[CheckResult]:
    """Verify all relative markdown links resolve to existing files or directories."""
    broken: list[str] = []
    total_links = 0
    total_files = 0
    for md_path in iter_repo_markdown_files(repo_root):
        total_files += 1
        text = md_path.read_text(encoding="utf-8-sig")
        for raw_target in extract_relative_links(text):
            total_links += 1
            path_part = raw_target.split("#", 1)[0]
            if not path_part:
                continue
            decoded = urllib.parse.unquote(path_part)
            if re.match(r"^[A-Za-z]:[/\\]", decoded):
                rel_md = md_path.relative_to(repo_root).as_posix()
                broken.append(f"{rel_md} -> non-portable drive link: {raw_target}")
                continue
            resolved = (md_path.parent / decoded).resolve()
            if not resolved.exists():
                rel_md = md_path.relative_to(repo_root).as_posix()
                broken.append(f"{rel_md} -> {raw_target}")

    if broken:
        return [
            CheckResult(
                "markdown_relative_links",
                "FAIL",
                f"{len(broken)} broken link(s) across {total_files} file(s): " + "; ".join(broken[:15]),
            )
        ]
    return [
        CheckResult(
            "markdown_relative_links",
            "PASS",
            f"Verified {total_links} relative link(s) across {total_files} markdown file(s) (0 broken).",
        )
    ]


def extract_textbox_text(single_visual: dict) -> str:
    """Collect plain text runs from a Power BI textbox visual."""
    chunks: list[str] = []
    for item in single_visual.get("objects", {}).get("general", []):
        for para in item.get("properties", {}).get("paragraphs", []):
            line_parts = [run.get("value", "") for run in para.get("textRuns", [])]
            joined = "".join(line_parts).strip()
            if joined:
                chunks.append(joined)
    return "\n".join(chunks).strip()


def load_layout_sections(zf: zipfile.ZipFile) -> list[dict]:
    """Read legacy sections or normalize PBIR page/visual files as in M3's d95d82c reader."""
    names = set(zf.namelist())
    if "Report/Layout" in names:
        return json.loads(zf.read("Report/Layout").decode("utf-16-le")).get("sections", [])

    page_paths = sorted(name for name in names if re.fullmatch(r"Report/definition/pages/[^/]+/page\.json", name))
    if not page_paths:
        raise ValueError("Missing Report/Layout or Report/definition pages inside .pbix archive.")
    metadata = "Report/definition/pages/pages.json"
    if metadata in names:
        order = json.loads(zf.read(metadata)).get("pageOrder", [])
        ordered_paths = [f"Report/definition/pages/{page_id}/page.json" for page_id in order]
        page_paths = list(dict.fromkeys(ordered_paths + page_paths))

    sections = []
    for page_path in page_paths:
        page = json.loads(zf.read(page_path))
        visual_prefix = page_path.removesuffix("page.json") + "visuals/"
        containers = []
        for name in sorted(n for n in names if n.startswith(visual_prefix) and n.endswith("/visual.json")):
            item = json.loads(zf.read(name))
            containers.append({
                "config": json.dumps({"singleVisual": item.get("visual") or {}}),
                "filters": json.dumps((item.get("filterConfig") or {}).get("filters") or []),
            })
        sections.append({
            "displayName": page["displayName"],
            "filters": json.dumps((page.get("filterConfig") or {}).get("filters") or []),
            "visualContainers": containers,
        })
    return sections


def required_conditions(condition: dict) -> Iterable[dict]:
    """Yield required predicates, without mistaking an OR branch for a filter."""
    if "And" in condition:
        yield from required_conditions(condition["And"]["Left"])
        yield from required_conditions(condition["And"]["Right"])
    else:
        yield condition


def saved_filter_terms(raw_filters: str) -> Iterable[tuple[dict, dict]]:
    for spec in json.loads(raw_filters or "[]") or []:
        definition = spec.get("filter") or {}
        sources = {ref["Name"]: ref.get("Entity") for ref in definition.get("From", [])}
        for clause in definition.get("Where", []):
            for condition in required_conditions(clause["Condition"]):
                yield condition, sources


def transaction_field(expr: dict, kind: str, name: str, sources: dict) -> bool:
    field = expr.get(kind, {})
    ref = field.get("Expression", {}).get("SourceRef", {})
    return field.get("Property") == name and ref.get("Entity", sources.get(ref.get("Source"))) == "TRANSACTIONS"


def has_scatter_threshold(raw_filters: str) -> bool:
    """Recognize the actual >= 100 predicate in the saved Power BI query."""
    for condition, sources in saved_filter_terms(raw_filters):
        comp = condition.get("Comparison", {})
        # ComparisonKind 2 is >=; 4 is <= with the operands reversed.
        operands = {2: ("Left", "Right"), 4: ("Right", "Left")}.get(comp.get("ComparisonKind"))
        if operands:
            measure, limit = (comp.get(key, {}) for key in operands)
            literal = limit.get("Literal", {}).get("Value", "")
            if transaction_field(measure, "Measure", "ScatterNumberTransactions", sources) and re.fullmatch(
                r"100(?:\.0+)?[dDlLmM]?", literal
            ):
                return True
    return False


def has_usa_page_filter(raw_filters: str) -> bool:
    """Recognize COUNTRY IN ('USA') or exact equality, scoped to one predicate."""
    usa = {"Literal": {"Value": "'USA'"}}
    for condition, sources in saved_filter_terms(raw_filters):
        membership = condition.get("In", {})
        fields = membership.get("Expressions", [])
        if len(fields) == 1 and membership.get("Values") == [[usa]]:
            if transaction_field(fields[0], "Column", "COUNTRY", sources):
                return True
        comp = condition.get("Comparison", {})
        if comp.get("ComparisonKind") == 0:
            left, right = comp.get("Left", {}), comp.get("Right", {})
            if right == usa and transaction_field(left, "Column", "COUNTRY", sources):
                return True
            if left == usa and transaction_field(right, "Column", "COUNTRY", sources):
                return True
    return False


def inspect_pbix_file(pbix_path: Path, repo_root: Path) -> list[CheckResult]:
    """Run CW3 static Power BI layout, no-map, filter, and <=600 word checks on a .pbix file."""
    rel = pbix_path.relative_to(repo_root).as_posix() if pbix_path.is_relative_to(repo_root) else str(pbix_path)
    is_starter = rel.startswith("Assignment_3/")
    results: list[CheckResult] = []

    size_mb = pbix_path.stat().st_size / (1024 * 1024)
    if size_mb >= 100:
        results.append(CheckResult(f"pbix_size:{rel}", "FAIL", f"{size_mb:.2f} MB exceeds GitHub 100 MB limit."))
    elif size_mb >= 50:
        results.append(CheckResult(f"pbix_size:{rel}", "WARN", f"{size_mb:.2f} MB approaches GitHub 100 MB limit."))

    try:
        with zipfile.ZipFile(pbix_path) as zf:
            sections = load_layout_sections(zf)
        return results + check_layout_sections(sections, rel, is_starter)
    except Exception as exc:
        return results + [CheckResult(f"pbix_layout:{rel}", "FAIL", f"Failed to parse .pbix layout: {exc}")]


def check_layout_sections(sections: list[dict], rel: str, is_starter: bool) -> list[CheckResult]:
    """Apply the same coursework constraints to either layout format."""
    results: list[CheckResult] = []
    map_visuals: list[str] = []
    has_p6_page = False
    p6_scatter_checks: list[bool] = []
    usa_filter_pages: list[str] = []
    word_violations: list[str] = []
    word_summaries: list[str] = []
    p7_counts: list[int] = []

    for section in sections:
        page_name = section.get("displayName", "<unnamed>")
        if "Problem 6" in page_name:
            has_p6_page = True
        if has_usa_page_filter(section.get("filters", "")):
            usa_filter_pages.append(page_name)

        page_text_chunks: list[str] = []
        for vc in section.get("visualContainers", []):
            cfg = json.loads(vc.get("config", "{}"))
            sv = cfg.get("singleVisual", {})
            vtype = sv.get("visualType", "")
            if vtype in MAP_VISUAL_TYPES:
                map_visuals.append(f"{page_name}:{vtype}")

            if "Problem 6" in page_name and vtype == "scatterChart":
                p6_scatter_checks.append(has_scatter_threshold(vc.get("filters", "")))

            if vtype == "textbox":
                txt = extract_textbox_text(sv)
                if txt and txt not in PLACEHOLDER_TEXTS:
                    page_text_chunks.append(txt)

        if ("Problem 6" in page_name or "Problem 7" in page_name) and page_text_chunks:
            combined = "\n".join(page_text_chunks)
            wc = count_english_words(combined)
            word_summaries.append(f"{page_name}={wc}w")
            if "Problem 7" in page_name:
                p7_counts.append(wc)
            elif wc > 600:
                word_violations.append(f"{page_name} has {wc} words (> 600 limit)")

    if p7_counts:
        total = sum(p7_counts)
        word_summaries.append(f"Problem 7 combined={total}w")
        if total > 600:
            word_violations.append(f"Problem 7 combined has {total} words (> 600 limit)")

    if map_visuals:
        results.append(
            CheckResult(f"pbix_no_maps:{rel}", "FAIL", f"Prohibited map visual(s) detected: {', '.join(map_visuals)}")
        )
    else:
        results.append(CheckResult(f"pbix_no_maps:{rel}", "PASS", f"0 map visuals across {len(sections)} page(s)."))

    if has_p6_page:
        if p6_scatter_checks and all(p6_scatter_checks):
            results.append(
                CheckResult(
                    f"pbix_p6_scatter_filter:{rel}",
                    "PASS",
                    "Problem 6 scatterChart retains ScatterNumberTransactions >= 100 filter.",
                )
            )
        else:
            results.append(
                CheckResult(
                    f"pbix_p6_scatter_filter:{rel}",
                    "FAIL",
                    "Problem 6 is missing its scatterChart or a scatterChart lacks ScatterNumberTransactions >= 100.",
                )
            )

    if usa_filter_pages:
        status = "INFO" if is_starter else "WARN"
        results.append(
            CheckResult(
                f"pbix_d3_usa_filter:{rel}",
                status,
                f"Page filter COUNTRY='USA' present on: {', '.join(usa_filter_pages)} (D3 requires explicit verification/handling).",
            )
        )

    if word_violations:
        results.append(CheckResult(f"pbix_word_limit:{rel}", "FAIL", "; ".join(word_violations)))
    else:
        summary = ", ".join(word_summaries) if word_summaries else "placeholder-only / no custom prose yet"
        results.append(CheckResult(f"pbix_word_limit:{rel}", "PASS", f"Problem 6/7 textbox <= 600 words ({summary})."))

    return results


def check_pbix_targets(repo_root: Path, extra_pbix: list[Path]) -> list[CheckResult]:
    """Discover and inspect Assignment_3 and workspaces .pbix files plus any explicit targets."""
    targets: list[Path] = []
    for folder in (repo_root / "Assignment_3", repo_root / "workspaces"):
        if folder.exists():
            targets.extend(sorted(folder.rglob("*.pbix")))
    for p in extra_pbix:
        resolved = p.resolve()
        if resolved not in [t.resolve() for t in targets]:
            targets.append(resolved)

    if not targets:
        return [CheckResult("pbix_static_checks", "WARN", "No .pbix files found under Assignment_3/ or workspaces/.")]

    results: list[CheckResult] = []
    for pbix in targets:
        if not pbix.is_file():
            results.append(CheckResult(f"pbix_missing:{pbix}", "FAIL", f"Specified .pbix not found: {pbix}"))
            continue
        results.extend(inspect_pbix_file(pbix, repo_root))
    return results


def check_narrative_markdowns(repo_root: Path) -> list[CheckResult]:
    """Check standalone P6_P7_Narratives*.md word counts under workspaces/ if present."""
    drafts = sorted((repo_root / "workspaces").rglob("P6_P7_Narratives*.md")) if (repo_root / "workspaces").exists() else []
    if not drafts:
        return [
            CheckResult(
                "p6_p7_narrative_drafts",
                "INFO",
                "No P6_P7_Narratives*.md draft in workspaces/ yet (checked when Member 2 adds draft).",
            )
        ]

    results: list[CheckResult] = []
    for draft in drafts:
        rel = draft.relative_to(repo_root).as_posix()
        text = draft.read_text(encoding="utf-8-sig")
        sections = re.split(r"(?m)^##\s+", text)
        checked_any = False
        for sec in sections:
            first_line, _, body = sec.partition("\n")
            if "Problem 6" in first_line or "Problem 7" in first_line:
                checked_any = True
                wc = count_english_words(body)
                status = "FAIL" if wc > 600 else "PASS"
                results.append(
                    CheckResult(
                        f"narrative_word_limit:{rel}:{first_line.strip()}",
                        status,
                        f"{wc} words (limit 600).",
                    )
                )
        if not checked_any:
            results.append(
                CheckResult(f"narrative_word_limit:{rel}", "WARN", "No '## Problem 6' or '## Problem 7' heading found.")
            )
    return results


def check_boundary_and_gitignore(repo_root: Path) -> list[CheckResult]:
    """Verify CW3 thinking boundary purity and required .gitignore patterns."""
    results: list[CheckResult] = []
    boundary = repo_root / "05_AI思考约束边界_课程对齐Prompt.md"
    if not boundary.is_file():
        results.append(CheckResult("thinking_boundary_purity", "FAIL", "Missing 05_AI思考约束边界_课程对齐Prompt.md"))
    else:
        hits = []
        for idx, line in enumerate(boundary.read_text(encoding="utf-8-sig").splitlines(), start=1):
            if FORBIDDEN_CW1_CW2_REGEX.search(line):
                hits.append(f"L{idx}")
        if hits:
            results.append(
                CheckResult(
                    "thinking_boundary_purity",
                    "FAIL",
                    f"Found CW1/CW2 terms in 05_AI思考约束边界_课程对齐Prompt.md at {', '.join(hits)}.",
                )
            )
        else:
            results.append(
                CheckResult(
                    "thinking_boundary_purity",
                    "PASS",
                    "05_AI思考约束边界_课程对齐Prompt.md contains 0 CW1/CW2 rule terms.",
                )
            )

    gitignore = repo_root / ".gitignore"
    required_patterns = (
        "handoff_logs/handoff_cache.sqlite3",
        "handoff_logs/LOG_SUMMARY.md",
        "workspaces/Antigravity/session_archive_*/",
    )
    if not gitignore.is_file():
        results.append(CheckResult("gitignore_rules", "FAIL", "Missing .gitignore"))
    else:
        gi_text = gitignore.read_text(encoding="utf-8-sig")
        missing = [p for p in required_patterns if p not in gi_text]
        if missing:
            results.append(CheckResult("gitignore_rules", "FAIL", "Missing .gitignore pattern(s): " + ", ".join(missing)))
        else:
            results.append(CheckResult("gitignore_rules", "PASS", "All required local cache/archive ignore rules present."))

    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Run BUSI2111 CW3 automated repository checks.")
    parser.add_argument("--pbix", action="append", default=[], help="Additional local .pbix path(s) to inspect.")
    parser.add_argument("--json-out", help="Optional path to write structured JSON check results.")
    parser.add_argument("--strict-warnings", action="store_true", help="Exit non-zero if any WARN occurs.")
    args = parser.parse_args()

    all_results: list[CheckResult] = []
    all_results.extend(check_source_manifest(REPO_ROOT))
    all_results.extend(check_handoff_logs(REPO_ROOT))
    all_results.extend(check_markdown_links(REPO_ROOT))
    all_results.extend(check_pbix_targets(REPO_ROOT, [Path(p) for p in args.pbix]))
    all_results.extend(check_narrative_markdowns(REPO_ROOT))
    all_results.extend(check_boundary_and_gitignore(REPO_ROOT))

    fails = [r for r in all_results if r.status == "FAIL"]
    warns = [r for r in all_results if r.status == "WARN"]

    for r in all_results:
        print(f"[{r.status}] {r.name}: {r.detail}")

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "summary": {
                "total": len(all_results),
                "fail": len(fails),
                "warn": len(warns),
                "scope": "Static repository integrity, SQL handoff logs, markdown links, .pbix layout/no-map/word-limit, and boundary purity; NOT Power BI Desktop DataModel execution.",
            },
            "checks": [asdict(r) for r in all_results],
        }
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\nSummary: {len(all_results)} checks | FAIL={len(fails)} | WARN={len(warns)}")
    if fails or (args.strict_warnings and warns):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
