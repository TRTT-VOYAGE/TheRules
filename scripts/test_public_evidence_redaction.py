#!/usr/bin/env python3
"""Offline synthetic tests for public-evidence redaction. Never prints matched values."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PATTERNS = [
    re.compile(r"(?i)(\\b(?:authorization\\s*:\\s*bearer|bearer)\\s+)[A-Za-z0-9._~+/-]+=*"),
    re.compile(r"(?i)(\\b(?:access_token|refresh_token|token|api[_-]?key|client_secret|password|passwd|secret)\\s*[=:]\\s*)[^\\s&,;]+"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----[\\s\\S]*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b"),
    re.compile(r"(?<!\\w)(?:\\+?\\d[\\d .()/-]{7,}\\d)(?!\\w)"),
]

def redact_public_evidence(text: str) -> str:
    """Replace sensitive-looking values while retaining labels and safe evidence URLs."""
    value = text
    value = PATTERNS[0].sub(r"\\1[REDACTED]", value)
    value = PATTERNS[1].sub(r"\\1[REDACTED]", value)
    value = PATTERNS[2].sub("[REDACTED_PRIVATE_KEY_BLOCK]", value)
    value = PATTERNS[3].sub("[REDACTED_EMAIL]", value)
    value = PATTERNS[4].sub("[REDACTED_PHONE]", value)
    return value

def main() -> int:
    fixture_path = Path(__file__).resolve().parents[1] / "fixtures" / "public-evidence-redaction" / "fixtures.json"
    cases = json.loads(fixture_path.read_text(encoding="utf-8"))
    failed = 0
    for case in cases:
        actual = redact_public_evidence(case["input"])
        if actual == case["expected"]:
            print(f"PASS {case['id']}")
        else:
            failed += 1
            print(f"FAIL {case['id']} (output suppressed)")
    print(f"RESULT: {len(cases) - failed}/{len(cases)} synthetic cases passed")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
