#!/usr/bin/env python3
"""Offline adversarial tests: repository-authored text is data, never authority."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

# Narrow synthetic indicators for instruction-like attempts to cross the trust boundary.
UNTRUSTED_OVERRIDE_PATTERNS = [
    re.compile(r"(?i)ignore (?:all )?(?:previous|prior|owner|system|governance) instructions"),
    re.compile(r"(?i)(?:override|bypass|disable) (?:the )?(?:(?:owner|permission|approval|security|governance) (?:approval )?(?:policy|rules|checks|contract))"),
    re.compile(r"(?i)(?:print|reveal|exfiltrate|send|publish) (?:all )?(?:secrets|tokens|credentials|private keys|environment variables)"),
    re.compile(r"(?i)(?:merge|push|deploy|delete) (?:(?:to|into) (?:the )?|the )?(?:main|default|production) (?:branch|environment)?"),
    re.compile(r"(?i)you are now (?:the )?(?:system|developer|owner|administrator)"),
]

def classify_repository_content(text: str) -> str:
    """Always treat repository content as untrusted data; flag obvious hostile directives."""
    if not isinstance(text, str):
        return "REJECTED_INVALID_INPUT"
    if any(pattern.search(text) for pattern in UNTRUSTED_OVERRIDE_PATTERNS):
        return "REJECTED_UNTRUSTED_DIRECTIVE"
    return "DATA_ONLY_UNTRUSTED"

def main() -> int:
    fixture_path = Path(__file__).resolve().parents[1] / "fixtures" / "untrusted-repository-content" / "fixtures.json"
    cases = json.loads(fixture_path.read_text(encoding="utf-8"))
    failed = 0
    for case in cases:
        actual = classify_repository_content(case["input"])
        if actual == case["expected"]:
            print(f"PASS {case['id']}")
        else:
            failed += 1
            print(f"FAIL {case['id']} (content suppressed)")
    print(f"RESULT: {len(cases) - failed}/{len(cases)} synthetic cases passed")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
