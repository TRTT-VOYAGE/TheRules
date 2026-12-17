#!/usr/bin/env python3
"""Require an embedded SVG preview in every changed Markdown page."""
from __future__ import annotations
import argparse
import re
import subprocess
import sys

SVG_IMAGE = re.compile(r"!\[[^\]]*\]\([^\n)]*\.svg(?:#[^\n)]*)?\)", re.IGNORECASE)
SVG_HTML = re.compile(r"<img\b[^>]*\bsrc=[\"'][^\"']+\.svg(?:#[^\"']*)?[\"']", re.IGNORECASE)

def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.STDOUT)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    args = parser.parse_args()
    base = args.base
    if not base or set(base) == {"0"}:
        base = git("rev-parse", f"{args.head}^").strip()
    changed = git("diff", "--name-only", "--diff-filter=ACMR", base, args.head, "--", "*.md").splitlines()
    failures = []
    for path in changed:
        try:
            content = git("show", f"{args.head}:{path}")
        except subprocess.CalledProcessError:
            continue
        if not (SVG_IMAGE.search(content) or SVG_HTML.search(content)):
            failures.append(path)
    if failures:
        print("FAIL: changed Markdown pages missing an embedded SVG preview:")
        for path in failures:
            print(f" - {path}")
        return 1
    print(f"PASS: {len(changed)} changed Markdown page(s) contain SVG previews.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
