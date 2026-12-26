"""
Focus ring contrast checker.
Verifies that every :focus-visible outline colour passes WCAG AA
against the actual background it appears on (the surface immediately
outside the element, since outline-offset pushes the ring outward).

Run directly: python tests/focus_ring_check.py
"""

import os
import re
import sys


def luminance(h):
    h = h.lstrip("#")
    vals = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    vals = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in vals]
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]


def contrast(h1, h2):
    l1, l2 = luminance(h1), luminance(h2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def grade(r):
    if r >= 7:
        return "AAA"
    if r >= 4.5:
        return "AA"
    if r >= 3.0:
        return "AA-Large"
    return "FAIL"


# Background immediately OUTSIDE each focusable element.
# outline-offset pushes the ring onto this colour.
IVORY        = "#F5F1E8"   # page bg — outside buttons, cards, lang-btn
FOREST_GREEN = "#0A3323"   # navbar bg — outside nav-item (ring inside navbar)

ELEMENT_BG = {
    "btn-primary":   IVORY,
    "btn-secondary": IVORY,
    "btn-ghost":     IVORY,
    "service-card":  IVORY,
    "lang-btn":      IVORY,
    "nav-item":      FOREST_GREEN,
}

NAVY  = "#0D1B2A"
TERRA = "#E07A5F"


def extract_focus_rings(css_path: str) -> list[tuple[str, str]]:
    """
    Returns list of (selector, ring_hex_upper) for every :focus-visible block.
    Parses selector as the full token ending in :focus-visible.
    """
    with open(css_path, encoding="utf-8") as f:
        css = f.read()

    results = []
    # Match   .some-selector:focus-visible { ... }
    pattern = re.compile(
        r"([\w.:#-]+:focus-visible)\s*\{([^}]+)\}",
        re.DOTALL,
    )
    for m in pattern.finditer(css):
        selector = m.group(1).strip()
        block    = m.group(2)
        color_m  = re.search(r"outline:[^;]*?(#[0-9a-fA-F]{6})", block)
        if not color_m:
            continue
        results.append((selector, color_m.group(1).upper()))

    return results


if __name__ == "__main__":
    css_path = os.path.join(
        os.path.dirname(__file__), "..", "assets", "styles.css"
    )

    rings = extract_focus_rings(css_path)

    if not rings:
        print("No :focus-visible outline declarations found.")
        sys.exit(1)

    col = 44
    print(f"\n  {'Selector':<{col}} {'Ring':<12} {'Ext bg':<14} {'Ratio':>6}  Grade")
    print("  " + "-" * 84)

    all_pass = True
    for selector, ring_hex in rings:
        matched_elem = next(
            (k for k in ELEMENT_BG if k in selector), None
        )
        if matched_elem is None:
            print(f"  {selector:<{col}} {ring_hex:<12} {'unknown bg':<14}  --      -- (add mapping)")
            all_pass = False
            continue

        ext_bg = ELEMENT_BG[matched_elem]
        r      = contrast(ring_hex, ext_bg)
        g      = grade(r)

        ring_name = "Terracotta" if ring_hex == TERRA.upper() else "Navy"
        bg_name   = "Ivory"      if ext_bg  == IVORY          else "ForestGreen"
        flag = "  ⚠ FAIL" if g == "FAIL" else ""
        if g == "FAIL":
            all_pass = False

        print(
            f"  {selector:<{col}} {ring_name:<12} {bg_name:<14} {r:>6.2f}  {g}{flag}"
        )

    print()
    print(
        "  Result:",
        "All focus rings pass AA or better." if all_pass else "One or more FAIL.",
    )
    print()
    sys.exit(0 if all_pass else 1)
