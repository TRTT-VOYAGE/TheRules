#!/usr/bin/env python3
"""Static contract checks for the GitOps and headless-pipeline blueprints.

This checks Markdown documentation consistency only; it does not execute
repository automation, migrate code, publish content, or certify runtime state.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

CONTRACTS = {
    "docs/104-REPOSITORY-SIX-HUB-GITOPS-BLUEPRINT.md": (
        "PROPOSED ARCHITECTURE",
        "DR-DK-SOVEREIGN-AI-OS",
        "TRTT-CLIENTFLOW",
        "TRTT-Voyage-Publishing-Website",
        "TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER",
        "GitHub-SEO-Spider-Web-",
        "TheRules",
        "INTAKE",
        "DEPENDENCY MAP",
        "OWNER AUTHORIZATION",
        "KEEP-SOURCE",
        "APPROVED-FOR-MIGRATION",
        "No code migration or operational automation is authorized",
    ),
    "docs/104-REPOSITORY-WORKFLOW-OPERATING-BLUEPRINT.md": (
        "PROPOSED OPERATING BLUEPRINT",
        "INTAKE",
        "INVENTORY",
        "CLASSIFY",
        "INSPECT",
        "DEPENDENCY MAP",
        "ADMISSION REVIEW",
        "OWNER AUTHORIZATION",
        "FEATURE BRANCH",
        "DIFF REVIEW",
        "OWNER MERGE",
        "POST-MERGE VERIFY",
        "NOT VERIFIED",
        "do not publish live without authorization",
    ),
    "docs/AI-OPERATING-METHOD-GITOPS-HEADLESS-PIPELINE.md": (
        "not a claim that every integration is already live",
        "FEATURE BRANCH",
        "TEST",
        "PR",
        "Read back every changed file from GitHub",
        "Wait for Owner review and merge",
        "DISCOVER",
        "SOURCE",
        "VERIFY",
        "EDITORIAL REVIEW",
        "OWNER APPROVAL",
        "PUBLISH",
        "VERIFY URL",
    ),
    "docs/104-REPOSITORY-SIX-HUB-GITOPS-BLUEPRINT.md": (
        "SIX CORE HUBS",
        "AUTOMATED GITOPS",
        "HEADLESS AI-POWERED CONTENT PIPELINE",
        "PRIVATE BOUNDARY",
        "OWNER AUTHORIZATION",
        "OWNER MERGE",
        "1M TRIGGER LEDGER",
    ),
}


def main() -> int:
    failures = []
    for relative_path, required_fragments in CONTRACTS.items():
        path = ROOT / relative_path
        if not path.is_file():
            failures.append(f"MISSING: {relative_path}")
            continue
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            failures.append(f"EMPTY: {relative_path}")
            continue
        for fragment in required_fragments:
            if fragment.casefold() not in content.casefold():
                failures.append(f"MISSING CONTRACT: {relative_path}: {fragment}")

    if failures:
        print("GitOps blueprint contract: FAIL")
        print("\n".join(failures))
        return 1

    print(f"GitOps blueprint contract: PASS ({len(CONTRACTS)} files, required gates present)")
    print("Scope: static Markdown documentation consistency only; runtime automation NOT TESTED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
