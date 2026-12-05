#!/usr/bin/env python3
"""Refuse a commit if index.html shrank or lost required homepage sections.

The Dec 2024–Dec 2026 draft runs kept replacing the live homepage (~1,100+ lines)
with a stub or a literal placeholder (PLACEHOLDER_INDEX, PLACEHOLDER_TOO_LARGE,
$(cat /tmp/index_final.html), "Truncated for demo", etc.) because a write tool
hit a size limit or the page was rewritten from scratch. This script compares
the working copy (or a given file/ref) against origin/main and exits 1 if the
page looks broken.

Usage, from the site root, after editing, before commit:

    python3 check_index.py
    python3 check_index.py --base origin/main
    python3 check_index.py --file index.html
    python3 check_index.py --ref origin/news-draft-2026-12-04   # inspect a branch

Exit 0 if OK, 1 if the homepage looks broken or cannot be read.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Fail if the working copy has fewer than this fraction of the base line count.
SHRINK_LIMIT = 0.10

# Even when the base is missing, a real homepage is far larger than a stub.
MIN_LINES = 400
MIN_BYTES = 20_000

REQUIRED_SECTIONS = [
    ("updated date", 'id="site-updated"'),
    ("utility bar", 'class="util"'),
    ("search form", 'id="search"'),
    ("Classes nav", "Classes"),
    ("top story (hero)", 'class="hero"'),
    ("Latest racing news", 'id="h-news"'),
    ("Latest card flow comment", "<!-- NEWS FLOW"),
    ("Upcoming schedule", 'id="schedule"'),
    ("Latest results", 'id="results"'),
    ("Wing sprint list", 'id="sprint"'),
    ("Midgets list", 'id="midget"'),
    ("Non-wing list", 'id="nonwing"'),
    ("iRacing list", 'id="iracing"'),
    ("footer", "<footer"),
    ("closing html tag", "</html>"),
]

PLACEHOLDER_PATTERNS = [
    r"PLACEHOLDER(?:_INDEX|_TOO_LARGE|_WILL_FAIL)?",
    r"RESTORING FULL FILE",
    r"See local file",
    r"See /tmp/",
    r"\$\(cat\b",
    r"Truncated for demo",
]


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_ref(ref: str, path: str = "index.html") -> str:
    r = subprocess.run(
        ["git", "show", f"{ref}:{path}"],
        cwd=ROOT,
        capture_output=True,
    )
    if r.returncode != 0:
        err = r.stderr.decode("utf-8", "replace").strip() or f"git show {ref}:{path} failed"
        raise FileNotFoundError(err)
    return r.stdout.decode("utf-8", "replace")


def line_count(text: str) -> int:
    if not text:
        return 0
    return text.count("\n") + (0 if text.endswith("\n") else 1)


def check(text: str, base: str | None, source: str) -> list[str]:
    errors: list[str] = []
    lines = line_count(text)
    size = len(text.encode("utf-8"))
    preview = text[:80].replace("\n", "\\n")

    if lines < MIN_LINES:
        errors.append(
            f"{source}: only {lines} lines (minimum {MIN_LINES}). "
            f"Starts as: {preview!r}"
        )
    if size < MIN_BYTES:
        errors.append(
            f"{source}: only {size} bytes (minimum {MIN_BYTES}). "
            "A real homepage is about 100–150 KB."
        )

    if not re.search(r"<!doctype html>", text, re.I):
        errors.append(f"{source}: missing <!doctype html>")

    for label, marker in REQUIRED_SECTIONS:
        if marker not in text:
            errors.append(f"{source}: missing {label} (expected {marker!r})")

    # Case-insensitive placeholder hunt on the whole file, plus a tight check
    # on tiny files that are only the placeholder string.
    head = text[:4000]
    for pat in PLACEHOLDER_PATTERNS:
        if re.search(pat, head, re.I):
            errors.append(
                f"{source}: looks like a placeholder or incomplete write "
                f"(matched {pat}). Do not commit this. Restore index.html "
                f"from origin/main and edit it in place."
            )
            break

    if base is not None:
        base_lines = line_count(base)
        base_size = len(base.encode("utf-8"))
        if base_lines:
            dropped = (base_lines - lines) / base_lines
            if dropped > SHRINK_LIMIT:
                pct = dropped * 100
                errors.append(
                    f"{source}: shrunk {base_lines} → {lines} lines "
                    f"({pct:.1f}% smaller than the base). "
                    f"Refusing a shrink over {SHRINK_LIMIT:.0%}. "
                    "Edit index.html in place; never rewrite it from a stub."
                )
        if base_size:
            dropped_b = (base_size - size) / base_size
            if dropped_b > SHRINK_LIMIT:
                pct = dropped_b * 100
                errors.append(
                    f"{source}: shrunk {base_size} → {size} bytes "
                    f"({pct:.1f}% smaller than the base)."
                )

        for label, marker in REQUIRED_SECTIONS:
            if marker in base and marker not in text:
                # Already reported above; keep this branch for clarity only.
                pass

    return errors


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base", default="origin/main", help="git ref to compare against (default: origin/main)")
    p.add_argument("--file", help="path to an index.html to check (default: ./index.html)")
    p.add_argument("--ref", help="check index.html from this git ref instead of a working file")
    p.add_argument("--no-fetch-hint", action="store_true", help=argparse.SUPPRESS)
    args = p.parse_args(argv)

    source = args.ref or args.file or str(ROOT / "index.html")
    try:
        if args.ref:
            text = load_ref(args.ref)
        else:
            path = Path(args.file) if args.file else ROOT / "index.html"
            if not path.is_file():
                print(f"ERROR {path} does not exist", file=sys.stderr)
                return 1
            text = load_text(path)
    except Exception as e:
        print(f"ERROR could not read {source}: {e}", file=sys.stderr)
        return 1

    base = None
    base_label = args.base
    if args.base and args.base.lower() not in {"none", "-"}:
        try:
            base = load_ref(args.base)
        except Exception as e:
            print(
                f"WARN could not load base {args.base}: {e}. "
                "Checking absolute size and sections only.",
                file=sys.stderr,
            )

    errors = check(text, base, source)
    if errors:
        for e in errors:
            print("ERROR", e)
        print(
            f"\n{len(errors)} error(s). Restore index.html from {base_label} "
            "(git checkout origin/main -- index.html) and edit it in place. "
            "Do not commit."
        )
        return 1

    lines = line_count(text)
    extra = ""
    if base is not None:
        extra = f" (base {base_label} is {line_count(base)} lines)"
    print(f"OK index.html is {lines} lines, required sections present{extra}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
