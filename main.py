#!/usr/bin/env python3
"""Entry program for 'The 3-Ingredient Home Recipe That Tastes Expensive'.

Writes one recipe line (at most 160 characters) to /output/entry.txt.
The line names three ordinary ingredients and the one technique that
makes the dish taste like fine dining: chicken thighs patted bone-dry
and seared skin-down untouched until the skin crackles, then basted
in foaming thyme butter the way a bistro pan finishes its chicken.
"""
import os
from pathlib import Path

LINE = (
    "Chicken thighs, butter, thyme: pat skin bone-dry, sear "
    "skin-down 8 min untouched, baste with foaming thyme butter "
    "— crackling skin, pure bistro."
)


def check_line(line):
    """Gate the line before writing: scorer validity + brief completeness.

    The brief's first criterion names three ingredients and the
    elevating trick; a named ingredient the method never uses fails
    it. Each ingredient below must appear twice in effect: once in
    the ingredient list and once applied in the method.
    """
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert "\n" not in line and line.strip(), "line must be one non-blank line"
    lowered = line.lower()
    for ingredient in ("chicken thighs", "butter", "thyme"):
        assert ingredient in lowered, f"missing ingredient: {ingredient}"
    assert "thyme butter" in lowered, "thyme must be applied, not just named"
    assert "8 min" in lowered, "trick needs its exact parameter"
    line.encode("utf-8")  # must encode cleanly for the UTF-8 scorer


def main():
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
