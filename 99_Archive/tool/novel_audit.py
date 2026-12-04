#!/usr/bin/env python3
"""
Zero-Token Mechanical Audit for chapters (word count, long paragraphs,
AI cliché blacklist, banned pronouns/actions from story_editing.md).
"""

import argparse
import re
import sys
from pathlib import Path

BANNED_SINGLE_OR_CLICHE = [
    "hoàn toàn",
    "toàn bộ",
    "toàn lực",
    "tột cùng",
    "cực độ",
    "hết cỡ",
    "tột độ",
    "dốc toàn bộ",
    "dồn toàn bộ",
    "sức bình sinh",
    "kinh hoàng",
    "rợn người",
    "ghê tởm",
    "tanh tưởi",
    "đến đáng sợ",
    "thấu xương",
    "bỗng chốc",
    "ngay khoảnh khắc",
    "trong khoảnh khắc sinh tử",
    "chớp mắt",
    "nửa nhịp",
    "nhổ nước bọt",
    "nhổ toẹt",
    "bản năng sinh tồn",
    "ranh giới giữa sự sống và cái chết",
    "chết là điều chắc chắn",
    "không thể tin được",
    "thời gian như ngừng trôi",
    "luồng điện chạy dọc sống lưng",
]

STRICT_BANNED_REGEX = [
    ("pronoun_may_tao", re.compile(r"\b(mày|tao)\b", re.IGNORECASE)),
    ("fallacy_khong_phai_ma_la", re.compile(r"không phải[^.!?]{1,60}\bmà là\b", re.IGNORECASE)),
    ("if_then_explain", re.compile(r"\bnếu\b[^.!?]{1,80}\bthì đã\b", re.IGNORECASE)),
]


def count_words(text: str) -> int:
    return len(re.findall(r"\S+", text))


def audit_file(fpath: Path):
    text = fpath.read_text(encoding="utf-8")
    lines = text.splitlines()
    total_words = count_words(text)

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    long_paras = [(i + 1, count_words(p)) for i, p in enumerate(paragraphs) if count_words(p) > 600]

    cliche_hits = {}
    for phrase in BANNED_SINGLE_OR_CLICHE:
        pat = re.compile(re.escape(phrase), re.IGNORECASE)
        matched_lines = [idx + 1 for idx, line in enumerate(lines) if pat.search(line)]
        if matched_lines:
            cliche_hits[phrase] = matched_lines

    strict_hits = {}
    for label, pat in STRICT_BANNED_REGEX:
        matched_lines = [idx + 1 for idx, line in enumerate(lines) if pat.search(line)]
        if matched_lines:
            strict_hits[label] = matched_lines

    VN_UPPER = "A-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝĂĐĨŨƠƯẠẢẤẦẨẪẬẮẰẲẴẶẸẺẼẾỀỂỄỆỈỊỌỎỐỒỔỖỘỚỜỞỠỢỤỦỨỪỬỮỰỲỴỶỸ"
    sfx_pattern = re.compile(rf"\b[{VN_UPPER}]{{2,}}\b")
    shout_sfx = []
    for idx, line in enumerate(lines):
        if line.lstrip().startswith("#"):
            continue
        for m in sfx_pattern.finditer(line):
            word = m.group(0)
            if word not in {"POV", "AI", "NPC", "PTSD", "CEO", "TP", "HCM", "THPT", "LUCIEN", "P"}:
                shout_sfx.append((idx + 1, word))

    print(f"AUDIT: {fpath.name} | WORDS: {total_words} | PARAGRAPHS: {len(paragraphs)}")
    if long_paras:
        print("LONG_PARAGRAPHS (>600w): " + ", ".join(f"P{p}({w}w)" for p, w in long_paras))
    if strict_hits:
        print("STRICT_BANNED:")
        for k, v in strict_hits.items():
            print(f"  - {k} x{len(v)} @ L{v}")
    if cliche_hits:
        print("CLICHE_BLACKLIST:")
        for k, v in sorted(cliche_hits.items(), key=lambda x: -len(x[1])):
            print(f"  - '{k}' x{len(v)} @ L{v}")
    if shout_sfx:
        print(f"UPPERCASE_SFX ({len(shout_sfx)}): " + ", ".join(f"{w}@L{l}" for l, w in shout_sfx[:15]))
    if not (long_paras or strict_hits or cliche_hits):
        print("STATUS: CLEAN")


def main():
    parser = argparse.ArgumentParser(description="0-Token mechanical audit for a chapter markdown file")
    parser.add_argument("file", help="Path to chapter markdown file")
    args = parser.parse_args()

    fpath = Path(args.file)
    if not fpath.exists():
        print(f"ERROR: File not found: {fpath}", file=sys.stderr)
        sys.exit(1)
    audit_file(fpath)


if __name__ == "__main__":
    main()
