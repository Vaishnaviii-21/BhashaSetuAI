"""
WCAG contrast ratio checker for the Bhasha Setu AI design palette.
Run directly: python tests/contrast_check.py
"""


def relative_luminance(r, g, b):
    vals = []
    for c in (r, g, b):
        c = c / 255
        vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def contrast(h1, h2):
    l1 = relative_luminance(*hex_to_rgb(h1))
    l2 = relative_luminance(*hex_to_rgb(h2))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def grade(ratio):
    if ratio >= 7:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3.0:
        return "AA-Large"  # passes only for large text (>=18pt regular / >=14pt bold)
    return "FAIL"


# Every pair that appears anywhere in the CSS or design system.
# Groups: text pairs used in production, then all Terracotta pairs, then
# decorative-only pairs kept for documentation.
PAIRS = [
    # ── Production text pairs ─────────────────────────────────────────────────
    ("Navy on Ivory            (body text)",              "#0D1B2A", "#F5F1E8"),
    ("Forest Green on Ivory    (headings)",               "#0A3323", "#F5F1E8"),
    ("Ivory on Forest Green    (btn-primary text)",       "#F5F1E8", "#0A3323"),
    ("Navy on White            (card body text)",         "#0D1B2A", "#FFFFFF"),
    ("Forest Green on White    (card headings)",          "#0A3323", "#FFFFFF"),
    ("Ivory on Navy            (chat user bubble)",       "#F5F1E8", "#0D1B2A"),
    ("Navy on Sage             (badge / border context)", "#0D1B2A", "#A7B89A"),
    ("Forest Green on Sage     (heading on Sage bg)",     "#0A3323", "#A7B89A"),
    ("Navy on Light Sage       (soft-prompt text)",       "#0D1B2A", "#EEF3EC"),
    ("Forest Green on Light Sage (soft-prompt heading)",  "#0A3323", "#EEF3EC"),
    ("Navy on disclaimer bg    (#fdf8f2)",                "#0D1B2A", "#fdf8f2"),

    # ── All Terracotta pairs — complete enumeration ────────────────────────────
    ("Terracotta on Ivory      (accent stripe bg)",       "#E07A5F", "#F5F1E8"),
    ("Terracotta on White      (accent stripe bg)",       "#E07A5F", "#FFFFFF"),
    ("Terracotta on Light Sage (accent stripe bg)",       "#E07A5F", "#EEF3EC"),
    ("Terracotta on Navy       (focus ring on dark)",     "#E07A5F", "#0D1B2A"),
    ("Terracotta on Forest Green (focus ring on btn)",    "#E07A5F", "#0A3323"),
    ("Navy on Terracotta       (hypothetical bg)",        "#0D1B2A", "#E07A5F"),
    ("Ivory on Terracotta      (hypothetical bg)",        "#F5F1E8", "#E07A5F"),

    # ── Decorative-only pair kept for documentation ───────────────────────────
    ("Ivory on Sage            (decorative — not text)",  "#F5F1E8", "#A7B89A"),
]


if __name__ == "__main__":
    col_w = 52
    print(f"\n  {'Pair':<{col_w}} {'Ratio':>6}  {'Grade'}")
    print("  " + "-" * 72)

    sections = [
        ("Production text pairs", 0, 11),
        ("All Terracotta pairs",  11, 18),
        ("Decorative only",       18, 19),
    ]

    for section_label, start, end in sections:
        print(f"\n  -- {section_label} --")
        for label, fg, bg in PAIRS[start:end]:
            r = contrast(fg, bg)
            g = grade(r)
            flag = "  ⚠" if g == "FAIL" else ""
            print(f"  {label:<{col_w}} {r:>6.2f}  {g}{flag}")

    print()
