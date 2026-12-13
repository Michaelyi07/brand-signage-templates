# -*- coding: utf-8 -*-
"""Batch plate generator: CSV rows -> filled SVG plates.

Shrink-or-wrap rule for Chinese company names (max 20 characters):
  W   = usable width of the name text area in the template (mm units)
  F0  = starting font size
  n   = character count (a CJK char is one full-width unit, an ASCII char
        counts 0.5)
  1. if n * F0 <= W: font = F0 (single line)
  2. elif W / n >= F_MIN (6): font = W / n  (shrink, single line)
  3. else: wrap into 2 lines of ceil(n / 2) chars each, font = min(F0, W / ceil(n/2))
The rule guarantees 20 characters never overflow (case 2 always applies for
W=170, F0=12: 170/20 = 8.5 >= 6).

Usage: python tools/gen_plates.py [batch_csv]
Outputs one plate_{room_no}.svg (or plate_{station_no}.svg for workstation
signs) under plates/, plus PNG screenshots of the three templates under
screenshots/.
"""
from __future__ import annotations

import csv
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from gen_templates import BATCH_ROWS, BATCH_CSV_HEADER  # noqa: E402

F_MIN = 6.0

# template -> (usable width W, starting font F0, output name key)
TEMPLATE_SPEC = {
    "door-sign": {"W": 170.0, "F0": 12.0, "key": "room_no"},
    "meeting-room-sign": {"W": 130.0, "F0": 12.0, "key": "room_no"},
    "workstation-sign": {"W": 74.0, "F0": 8.0, "key": "station_no"},
}


def effective_len(text: str) -> float:
    """CJK char = 1.0 width unit, ASCII char = 0.5."""
    return sum(1.0 if ord(ch) > 0x2E7F else 0.5 for ch in text)


def shrink_font(text: str, W: float, F0: float) -> tuple[float, int]:
    """Return (font_size, line_count) following the shrink-or-wrap rule."""
    n = max(effective_len(text), 1.0)
    if n * F0 <= W:
        return F0, 1
    if W / n >= F_MIN:
        return W / n, 1
    per_line = math.ceil(n / 2)
    return min(F0, W / per_line), 2


def pictogram_inline(slug: str) -> str:
    """Inline the pictogram's inner elements as a positioned <g> (or empty)."""
    if not slug or slug in ("-", ""):
        return ""
    icon_path = ROOT / "svg" / "icons" / f"{slug}.svg"
    if not icon_path.exists():
        return ""
    inner = re.sub(r"^<svg[^>]*>", "", icon_path.read_text(encoding="utf-8").strip())
    inner = re.sub(r"</svg>$", "", inner).strip()
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    inner = re.sub(r"<!--.*?-->", "", inner, flags=re.S)
    # drop the outer frame rect; keep only the glyph
    inner = re.sub(r'<rect x="1" y="1" width="98" height="98"[^/]*/>', "", inner)
    return f'<g data-pictogram="{slug}" transform="translate(152 58) scale(0.34)">{inner.strip()}</g>'


def fill(template: str, row: dict) -> tuple[str, float, int]:
    spec = TEMPLATE_SPEC[template]
    name = row["company_name"]
    font, lines = shrink_font(name, spec["W"], spec["F0"])
    body = (ROOT / "templates" / f"{template}.svg.tmpl").read_text(encoding="utf-8")
    body = body.replace("{{company_font_size}}", f"{font:.2f}")
    body = body.replace("{{company_font_size_sub}}", f"{font:.2f}")
    body = body.replace("{{pictogram_g}}", pictogram_inline(row.get("pictogram", "")))
    for field in ("room_no", "company_name", "capacity", "station_no"):
        body = body.replace("{{" + field + "}}", row.get(field, "-"))
    return body, font, lines


def write_batch(csv_path: Path | None) -> int:
    (ROOT / "plates").mkdir(exist_ok=True)
    rows = []
    if csv_path:
        with open(csv_path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    else:
        rows = [dict(zip(BATCH_CSV_HEADER.strip().split(","), r)) for r in BATCH_ROWS]

    count = 0
    for row in rows:
        if row.get("station_no", "-") != "-":
            body, font, _ = fill("workstation-sign", row)
            name_key = row["station_no"]
        else:
            body, font, _ = fill("door-sign", row)
            name_key = row["room_no"]
        out = ROOT / "plates" / f"plate_{name_key}.svg"
        out.write_text(body, encoding="utf-8")
        count += 1
    return count


def shoot(svg_path: Path, png_path: Path) -> None:
    """Headless Chromium screenshot of the SVG (system fonts, no tofu)."""
    browser = None
    for cand in (
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
    ):
        if Path(cand).exists():
            browser = cand
            break
    assert browser, "no chromium-based browser found"
    png_path.unlink(missing_ok=True)
    subprocess.run(
        [browser, "--headless=new", "--disable-gpu", f"--screenshot={png_path.resolve()}",
         "--window-size=900,640", "--default-background-color=FFFFFFFF",
         svg_path.resolve().as_uri()],
        check=True, capture_output=True, timeout=60,
    )
    assert png_path.exists(), f"screenshot not produced: {png_path}"


def write_stress_screenshots() -> None:
    """20-character stress rows for the three templates + PNG screenshots."""
    stress_name = "甲乙丙丁戊己庚辛壬癸甲乙丙丁戊己庚辛壬癸"  # exactly 20 CJK chars
    stress_room = stress_name  # same exactly-20-CJK string
    stress = {
        "door-sign": {"room_no": "A-201", "company_name": stress_name, "capacity": "0", "station_no": "-", "pictogram": "meeting-room"},
        "meeting-room-sign": {"room_no": stress_room, "company_name": "Example Technology Co., Ltd.", "capacity": "12", "station_no": "-", "pictogram": ""},
        "workstation-sign": {"room_no": "A-201", "company_name": stress_name, "capacity": "0", "station_no": "W-999", "pictogram": ""},
    }
    (ROOT / "plates").mkdir(exist_ok=True)
    (ROOT / "screenshots").mkdir(exist_ok=True)

    for i, (tpl, row) in enumerate(stress.items(), start=1):
        spec = TEMPLATE_SPEC[tpl]
        # the long text is the company name on door/workstation signs and the
        # room name on the meeting room sign
        long_text = row["room_no"] if tpl == "meeting-room-sign" else row["company_name"]
        font, lines = shrink_font(long_text, spec["W"], spec["F0"])
        assert effective_len(long_text) == 20.0, "stress rows must be exactly 20 CJK chars"
        n = effective_len(long_text)
        per_line = n / lines  # wrap splits across `lines` lines
        assert per_line * font <= spec["W"] + 0.01, (
            f"overflow: {tpl} {n:g} chars at font {font:.2f}, {lines} line(s) exceeds W={spec['W']}"
        )
        body, _, _ = fill(tpl, row)
        svg_path = ROOT / "plates" / f"stress_{i}_{tpl}.svg"
        svg_path.write_text(body, encoding="utf-8")
        shoot(svg_path, ROOT / "screenshots" / f"stress_{i}_{tpl}.png")
        print(f"stress {tpl}: font={font:.2f} lines={lines} -> screenshots/stress_{i}_{tpl}.png")


if __name__ == "__main__":
    csv_arg = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    n = write_batch(csv_arg)
    print(f"batch generated: {n} plates")
    write_stress_screenshots()
