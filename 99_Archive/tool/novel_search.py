#!/usr/bin/env python3
"""
Zero-Token Search & Context Slicer for the Novel workspace.
Searches official chapters (excluding _drafts by default), canon, or outlines
and returns compact line matches to keep LLM context minimal.
"""

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SCOPE_DIRS = {
    "chapters": ["chapters"],
    "canon": ["canon"],
    "outline": ["outline", "00_Index"],
    "state": ["chapters/session_state", "00_Index"],
    "all": ["chapters", "canon", "outline", "00_Index"],
}

DEFAULT_EXCLUDES = {"_drafts", "99_Archive", ".git", ".agents", "References"}


def iter_target_files(scope: str, include_drafts: bool, include_refs: bool):
    dirs = SCOPE_DIRS.get(scope, ["chapters", "canon", "outline", "00_Index"])
    excludes = set(DEFAULT_EXCLUDES)
    if scope == "chapters":
        excludes.add("session_state")
    if include_drafts:
        excludes.discard("_drafts")
    if include_refs:
        excludes.discard("References")

    seen = set()
    for rel_dir in dirs:
        base = ROOT / rel_dir
        if not base.exists():
            continue
        for root, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in excludes)
            for fname in sorted(filenames):
                if not fname.endswith(".md"):
                    continue
                fpath = Path(root) / fname
                if fpath not in seen:
                    seen.add(fpath)
                    yield fpath


def search_file(fpath: Path, pattern: re.Pattern, context: int, max_matches: int):
    try:
        lines = fpath.read_text(encoding="utf-8").splitlines()
    except Exception:
        return []

    hits = []
    for idx, line in enumerate(lines):
        if pattern.search(line):
            start = max(0, idx - context)
            end = min(len(lines), idx + context + 1)
            snippet = []
            for j in range(start, end):
                prefix = ">" if j == idx else " "
                snippet.append(f"  {prefix} L{j+1}: {lines[j].strip()}")
            hits.append((idx + 1, "\n".join(snippet)))
            if len(hits) >= max_matches:
                break
    return hits


def main():
    parser = argparse.ArgumentParser(description="0-Token compact search across Novel files")
    parser.add_argument("query", help="Keyword or regex pattern to search")
    parser.add_argument(
        "--scope",
        choices=list(SCOPE_DIRS.keys()),
        default="chapters",
        help="Search scope (default: chapters)",
    )
    parser.add_argument("--include-drafts", action="store_true", help="Include _drafts folders")
    parser.add_argument("--include-refs", action="store_true", help="Include canon/References")
    parser.add_argument("--context", type=int, default=0, help="Context lines before/after match")
    parser.add_argument("--max-per-file", type=int, default=10, help="Max matches per file")
    parser.add_argument("--case-sensitive", action="store_true", help="Case-sensitive match")
    parser.add_argument("--count-only", action="store_true", help="Print only file hit counts")
    args = parser.parse_args()

    flags = 0 if args.case_sensitive else re.IGNORECASE
    try:
        pattern = re.compile(args.query, flags)
    except re.error as exc:
        print(f"ERROR: Invalid regex '{args.query}': {exc}", file=sys.stderr)
        sys.exit(2)

    total_hits = 0
    matched_files = 0
    output_blocks = []

    for fpath in iter_target_files(args.scope, args.include_drafts, args.include_refs):
        hits = search_file(fpath, pattern, args.context, args.max_per_file)
        if not hits:
            continue
        matched_files += 1
        total_hits += len(hits)
        rel = fpath.relative_to(ROOT)
        if args.count_only:
            output_blocks.append(f"- {rel}: {len(hits)} hit(s)")
        else:
            lines_str = "\n".join(h[1] for h in hits)
            output_blocks.append(f"[{rel}] ({len(hits)} hit(s))\n{lines_str}")

    print(f"QUERY: {args.query} | SCOPE: {args.scope} | FILES: {matched_files} | HITS: {total_hits}")
    if output_blocks:
        print("\n".join(output_blocks))
    else:
        print("NO_MATCH")


if __name__ == "__main__":
    main()
