#!/usr/bin/env python3
"""Validate the Trigger Explorer SVG assets as XML and accessible images."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SVG_NS = "http://www.w3.org/2000/svg"
EXPECTED = [
    ROOT / "assets/brand/trigger-explorer-master-tree.svg",
    ROOT / "assets/brand/pr-185-visual-first-repository-map.svg",
    *[
        ROOT / f"assets/brand/trigger-explorer/domains/domain-{number:02d}.svg"
        for number in range(1, 21)
    ],
]
VIEWBOX_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?$")


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    relative = path.relative_to(ROOT).as_posix()

    if not path.is_file():
        return [f"{relative}: required SVG file is missing"]

    try:
        tree = ET.parse(path)
    except (ET.ParseError, OSError) as exc:
        return [f"{relative}: XML parse failed: {exc}"]

    root = tree.getroot()
    if root.tag != f"{{{SVG_NS}}}svg":
        errors.append(f"{relative}: root element is not an SVG namespace <svg>")

    viewbox = root.attrib.get("viewBox", "").replace(",", " ").split()
    if len(viewbox) != 4 or not all(VIEWBOX_NUMBER.fullmatch(value) for value in viewbox):
        errors.append(f"{relative}: viewBox must contain four numeric values")
    elif float(viewbox[2]) <= 0 or float(viewbox[3]) <= 0:
        errors.append(f"{relative}: viewBox width and height must be positive")

    ids = [element.attrib["id"] for element in root.iter() if "id" in element.attrib]
    duplicates = sorted(value for value, count in Counter(ids).items() if count > 1)
    if duplicates:
        errors.append(f"{relative}: duplicate id values: {', '.join(duplicates)}")

    id_set = set(ids)
    title = root.find(f"{{{SVG_NS}}}title")
    description = root.find(f"{{{SVG_NS}}}desc")
    if title is None or not (title.text or "").strip():
        errors.append(f"{relative}: non-empty <title> is required")
    if description is None or not (description.text or "").strip():
        errors.append(f"{relative}: non-empty <desc> is required")
    if root.attrib.get("role") != "img":
        errors.append(f"{relative}: root role must be 'img'")

    labelled_by = root.attrib.get("aria-labelledby", "").split()
    if not labelled_by:
        errors.append(f"{relative}: aria-labelledby must reference title/description IDs")
    elif any(value not in id_set for value in labelled_by):
        errors.append(f"{relative}: aria-labelledby contains an unresolved ID")

    for element in root.iter():
        for attribute, value in element.attrib.items():
            if attribute.rsplit("}", 1)[-1] == "href" and value and not value.startswith("#"):
                errors.append(f"{relative}: external href is not allowed ({value})")
            if "url(" in value and not re.search(r"url\(\s*['\"]?#", value):
                errors.append(f"{relative}: external or unresolved CSS url() reference")
    return errors


def main() -> int:
    failures = [error for path in EXPECTED for error in validate(path)]
    if failures:
        print("FAIL: Trigger Explorer SVG validation found problems:")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print(f"PASS: {len(EXPECTED)} Trigger Explorer SVG files are well-formed and accessible.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
