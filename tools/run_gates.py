# -*- coding: utf-8 -*-
"""Four delivery gates, each printing PASS/<numbers> (per the bid gates).

G1 file parity:  24 SVGs, names one-to-one with the inventory list (empty
                 symmetric difference).
G2 overflow:     20-Chinese-character name in the 3 templates does not
                 overflow (rule math + 3 screenshots present).
G3 batch match:  10 plates generated from the 10 CSV rows, content matching
                 the CSV entry by entry.
G4 inventory:    24 rows, each annotated with treatment in
                 {national_standard, relined}.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from gen_plates import TEMPLATE_SPEC, effective_len, shrink_font  # noqa: E402
from gen_templates import BATCH_ROWS  # noqa: E402

failures: list[str] = []


def gate(name: str, ok: bool, detail: str) -> None:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        failures.append(name)


def main() -> None:
    # ---- G1: file parity -------------------------------------------------
    inventory = list(csv.DictReader(open(ROOT / "inventory.csv", encoding="utf-8")))
    manifest_files = {r["file"] for r in inventory}
    actual_files = {p.name for p in (ROOT / "svg" / "icons").glob("*.svg")}
    svg_count = len(actual_files)
    diff = manifest_files ^ actual_files
    gate("G1 parity", svg_count == 24 and len(manifest_files) == 24 and not diff,
         f"svg_count={svg_count} manifest={len(manifest_files)} diff={len(diff)}")

    # ---- G2: 20-char overflow in the 3 templates -------------------------
    long_name = "甲乙丙丁戊己庚辛壬癸甲乙丙丁戊己庚辛壬癸"
    assert effective_len(long_name) == 20.0
    overflow = 0
    shots = 0
    for tpl, spec in TEMPLATE_SPEC.items():
        font, lines = shrink_font(long_name, spec["W"], spec["F0"])
        per_line = 20.0 / lines
        if per_line * font > spec["W"] + 0.01:
            overflow += 1
    shots = len(list((ROOT / "screenshots").glob("stress_*.png")))
    gate("G2 overflow", overflow == 0 and shots == 3, f"templates=3 overflow_count={overflow} screenshots={shots}")

    # ---- G3: batch content match ----------------------------------------
    expected = {f"plate_{r[0]}.svg" for r in BATCH_ROWS}
    plates = {p.name for p in (ROOT / "plates").glob("plate_*.svg")}
    match_all = True
    for r in BATCH_ROWS:
        plate = ROOT / "plates" / f"plate_{r[0]}.svg"
        if not plate.exists():
            match_all = False
            continue
        text = plate.read_text(encoding="utf-8")
        for field, value in zip(("room_no", "company_name", "capacity", "station_no"), r):
            if field == "company_name":
                # font size is injected next to the text element
                if f">{value}</text>" not in text:
                    match_all = False
            elif value != "-":
                if value not in text:
                    match_all = False
        if r[4] not in ("-", "") and 'data-pictogram="%s"' % r[4] not in text:
            match_all = False
    gate("G3 batch", len(plates) == 10 and plates == expected and match_all,
         f"batch={len(plates)} expected={len(expected)} csv_match={match_all}")

    # ---- G4: inventory annotations ---------------------------------------
    annotated = sum(1 for r in inventory if r["treatment"] in ("national_standard", "relined"))
    gate("G4 inventory", len(inventory) == 24 and annotated == 24,
         f"inventory_24={len(inventory) == 24} annotated={annotated}")

    if failures:
        print("GATES FAILED:", failures)
        sys.exit(1)
    print("ALL GATES PASS")


if __name__ == "__main__":
    main()
