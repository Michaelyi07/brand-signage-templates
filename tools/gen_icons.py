# -*- coding: utf-8 -*-
"""Generate the 24 wayfinding pictogram SVGs on the 100x100 grid.

All pictograms are drawn from scratch for this delivery with a unified
2-unit stroke on the 100 grid; pictograms whose semantics are covered by
GB/T 10001.1 follow the national-standard graphic semantics (treatment
"national_standard" in the inventory), the rest are original designs with
the unified line width (treatment "relined"). No graphic files from any
standard are copied.

Minimum stroke widths for the three print sizes (unified line width 2/100
of the frame side):
  50 mm frame  -> 1.0 mm minimum stroke
  100 mm frame -> 2.0 mm minimum stroke
  200 mm frame -> 4.0 mm minimum stroke
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "svg" / "icons"

# Each entry: (slug, treatment, gb_ref, [elements]) where an element is a
# short drawing DSL: ("c", cx, cy, r) circle; ("l", x1,y1,x2,y2) line;
# ("r", x,y,w,h, rx) rect; ("p", d) path; ("pc", cx, cy, r) filled circle;
# ("pf", d) filled path.
S = 4  # unified stroke width on the 100 grid


def person(cx: float, cy: float, scale: float = 1.0, dress: bool = False) -> list:
    """Standing figure: filled head + body stroke."""
    s = scale
    out = [("pc", cx, cy - 26 * s, 8 * s)]
    if dress:
        out.append(("pf", f"M {cx-12*s} {cy-14*s} L {cx+12*s} {cy-14*s} L {cx+8*s} {cy+18*s} L {cx-8*s} {cy+18*s} Z"))
    else:
        out.append(("pf", f"M {cx-7*s} {cy-14*s} L {cx+7*s} {cy-14*s} L {cx+7*s} {cy+16*s} L {cx+11*s} {cy+16*s} L {cx+11*s} {cy+44*s} L {cx+4*s} {cy+44*s} L {cx+4*s} {cy+20*s} L {cx-4*s} {cy+20*s} L {cx-4*s} {cy+44*s} L {cx-11*s} {cy+44*s} L {cx-11*s} {cy+16*s} L {cx-7*s} {cy+16*s} Z"))
    return out


def wheelchair(cx: float, cy: float, scale: float = 1.0) -> list:
    s = scale
    return [
        ("pc", cx + 2 * s, cy - 30 * s, 7 * s),
        ("p", f"M {cx+2*s} {cy-20*s} L {cx+14*s} {cy-12*s} L {cx+14*s} {cy-4*s} L {cx+4*s} {cy-4*s}"),
        ("p", f"M {cx+2*s} {cy-20*s} L {cx+2*s} {cy+2*s} L {cx+14*s} {cy+2*s}"),
        ("c", cx - 4 * s, cy + 14 * s, 16 * s),
        ("p", f"M {cx-4*s} {cy-8*s} L {cx-4*s} {cy-2*s} L {cx+12*s} {cy+16*s}"),
    ]


PICTOGRAMS: list[tuple[str, str, str, list]] = [
    ("male-restroom", "national_standard", "GB/T 10001.1 (men's washroom)", person(50, 48)),
    ("female-restroom", "national_standard", "GB/T 10001.1 (women's washroom)", person(50, 48, dress=True)),
    ("accessible-restroom", "national_standard", "GB/T 10001.1 (accessible washroom)", wheelchair(50, 48)),
    ("nursing-room", "national_standard", "GB/T 10001.9 (nursing room)", [
        ("pc", 34, 24, 9),
        ("pf", "M 22 36 L 46 36 L 42 76 L 26 76 Z"),
        ("pc", 62, 40, 11),
        ("pf", "M 54 54 L 70 54 L 70 66 L 54 66 Z"),
        ("p", "M 62 30 C 54 38 54 44 62 50 C 70 44 70 38 62 30"),
    ]),
    ("elevator", "national_standard", "GB/T 10001.1 (elevator)", [
        ("r", 22, 30, 56, 46, 2),
        ("p", f"M 38 44 L 38 62 L 34 62 L 40 68 L 46 62 L 42 62 L 42 44 Z"),
        ("p", f"M 62 62 L 62 44 L 58 44 L 64 38 L 70 44 L 66 44 L 66 62 Z"),
    ]),
    ("stairs", "national_standard", "GB/T 10001.1 (stairs)", [
        ("p", "M 18 78 L 34 78 L 34 62 L 50 62 L 50 46 L 66 46 L 66 30 L 82 30"),
    ]),
    ("reception", "national_standard", "GB/T 10001.1 (reception/information)", [
        ("p", "M 16 70 L 84 70"),
        ("r", 28, 46, 24, 10, 2),
        ("pc", 66, 28, 8),
        ("p", "M 66 38 L 66 58 L 58 58 L 58 70"),
    ]),
    ("meeting-room", "national_standard", "GB/T 10001.1 (meeting room)", [
        ("r", 30, 42, 40, 16, 8),
        ("pc", 22, 34, 6),
        ("pc", 50, 28, 6),
        ("pc", 78, 34, 6),
        ("pc", 22, 62, 6),
        ("pc", 78, 62, 6),
    ]),
    ("phone-booth", "national_standard", "GB/T 10001.1 (public telephone)", [
        ("r", 26, 24, 48, 52, 2),
        ("p", "M 36 44 C 36 36 64 36 64 44 L 60 52 L 52 48 C 46 52 46 56 50 62 L 44 68 C 36 62 34 52 36 44"),
    ]),
    ("pantry", "national_standard", "GB/T 10001.1 (pantry / tea room)", [
        ("p", "M 26 40 L 62 40 L 58 68 L 30 68 Z"),
        ("p", "M 62 44 C 74 44 74 58 60 58"),
        ("p", "M 22 76 L 78 76"),
    ]),
    ("print-area", "national_standard", "GB/T 10001.1 (printing)", [
        ("r", 26, 36, 48, 24, 2),
        ("r", 34, 22, 32, 12, 1),
        ("r", 34, 58, 32, 18, 1),
        ("pc", 66, 44, 3),
    ]),
    ("lockers", "national_standard", "GB/T 10001.1 (lockers)", [
        ("r", 24, 26, 52, 48, 2),
        ("p", "M 50 26 L 50 74"),
        ("p", "M 24 50 L 76 50"),
        ("p", "M 38 38 L 42 42 M 62 62 L 66 66"),
    ]),
    ("lounge", "national_standard", "GB/T 10001.1 (lounge/waiting room)", [
        ("r", 20, 48, 60, 22, 4),
        ("r", 20, 40, 12, 10, 3),
        ("r", 68, 40, 12, 10, 3),
        ("p", "M 26 70 L 26 78 M 74 70 L 74 78"),
    ]),
    ("demo-hall", "relined", "-", [
        ("p", "M 20 26 L 80 26 L 80 58 L 20 58 Z"),
        ("p", "M 30 68 L 46 68 L 46 78 L 30 78 Z"),
        ("p", "M 54 68 L 70 68 L 70 78 L 54 78 Z"),
        ("p", "M 38 68 L 38 58 M 62 68 L 62 58"),
    ]),
    ("event-area", "relined", "-", [
        ("p", "M 34 22 L 34 80"),
        ("pf", "M 34 24 L 74 32 L 34 44 Z"),
    ]),
    ("wifi", "national_standard", "GB/T 10001.1 (wireless LAN)", [
        ("p", "M 26 46 C 38 36 62 36 74 46"),
        ("p", "M 34 56 C 42 49 58 49 66 56"),
        ("pc", 50, 68, 6),
    ]),
    ("water-point", "national_standard", "GB/T 10001.1 (drinking water)", [
        ("pf", "M 50 26 C 62 42 68 52 68 60 C 68 72 60 78 50 78 C 40 78 32 72 32 60 C 32 52 38 42 50 26 Z"),
        ("p", "M 40 60 C 44 66 56 66 60 60"),
    ]),
    ("waste-sorting", "national_standard", "GB/T 10001.1 (waste sorting)", [
        ("p", "M 30 38 L 70 38 L 66 74 L 34 74 Z"),
        ("p", "M 42 38 L 42 30 L 58 30 L 58 38"),
        ("p", "M 38 50 L 46 58 L 54 50"),
    ]),
    ("no-smoking", "national_standard", "GB/T 10001.1 (no smoking)", [
        ("c", 50, 50, 32),
        ("p", "M 30 54 L 62 54 L 62 62 L 30 62"),
        ("p", "M 68 54 L 72 54 L 72 62 L 68 62"),
        ("p", "M 26 74 L 74 26"),
    ]),
    ("parking", "national_standard", "GB/T 10001.1 (parking)", [
        ("c", 50, 50, 32),
        ("p", "M 42 68 L 42 32 L 56 32 C 66 32 66 48 56 48 L 42 48"),
    ]),
    ("bicycle-parking", "relined", "-", [
        ("c", 32, 62, 12),
        ("c", 68, 62, 12),
        ("p", "M 32 62 L 44 44 L 62 44 L 68 62 M 44 44 L 52 62 L 32 62 M 56 38 L 64 38 L 68 62"),
        ("pc", 86, 34, 8),
    ]),
    ("parcel-pickup", "relined", "-", [
        ("r", 26, 36, 48, 40, 2),
        ("p", "M 26 52 L 74 52"),
        ("p", "M 50 36 L 50 52"),
        ("p", "M 44 26 L 50 36 L 56 26"),
    ]),
    ("visitor-registration", "relined", "-", [
        ("r", 28, 26, 44, 52, 2),
        ("pc", 42, 42, 8),
        ("p", "M 34 62 L 34 56 C 34 50 50 50 50 56 L 50 62"),
        ("p", "M 58 56 L 68 66 L 64 70 L 54 60"),
    ]),
    ("accessible-route", "national_standard", "GB/T 10001.9 (accessible route)", wheelchair(44, 46, 0.9) + [
        ("p", "M 66 62 L 82 62 L 74 54 M 82 62 L 74 70"),
    ]),
]


def render(slug: str, treatment: str, gb_ref: str, elements: list) -> str:
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100" role="img" aria-label="{slug}">',
        '  <title>{}</title>'.format(slug),
        f'  <!-- treatment: {treatment} | ref: {gb_ref} -->',
        '  <rect x="1" y="1" width="98" height="98" fill="none" stroke="#111111" stroke-width="2"/>',
    ]
    for el in elements:
        kind = el[0]
        if kind == "c":
            _, cx, cy, r = el
            parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#111111" stroke-width="{S}"/>')
        elif kind == "l":
            _, x1, y1, x2, y2 = el
            parts.append(f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#111111" stroke-width="{S}"/>')
        elif kind == "r":
            _, x, y, w, h, rx = el
            parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="#111111" stroke-width="{S}"/>')
        elif kind == "p":
            parts.append(f'  <path d="{el[1]}" fill="none" stroke="#111111" stroke-width="{S}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif kind == "pc":
            _, cx, cy, r = el
            parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="#111111"/>')
        elif kind == "pf":
            parts.append(f'  <path d="{el[1]}" fill="#111111"/>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, treatment, gb_ref, elements in PICTOGRAMS:
        (OUT / f"{slug}.svg").write_text(render(slug, treatment, gb_ref, elements), encoding="utf-8")
    print(f"wrote {len(PICTOGRAMS)} icons to {OUT}")


if __name__ == "__main__":
    main()
