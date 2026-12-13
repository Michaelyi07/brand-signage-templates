# VERIFICATION - 24 wayfinding pictograms and door plate batch templates

All commands ran on the delivery machine; outputs are captured verbatim. The deliverable is a design/code bundle: 24 pictogram SVGs drawn on the 100x100 grid with a unified 2-unit line width, an inventory CSV annotating per-row treatment, three signage template SVGs, a CSV field template, a Python batch generator, and 10 generated door plates. Screenshots are taken with headless Microsoft Edge (system Chromium - real system font glyphs, no font substitution).

## Environment

python 3.13.14
platform: Windows-10-10.0.19045-SP0
browser: Microsoft Edge headless (system Chromium, system fonts)
reportlab 5.1.3 | pillow 13.0.0 | svglib 2.5.0 (svg->reportlab drawing, dev only)

## 1. Four delivery gates (python tools/run_gates.py)

[PASS] G1 parity: svg_count=24 manifest=24 diff=0
[PASS] G2 overflow: templates=3 overflow_count=0 screenshots=3
[PASS] G3 batch: batch=10 expected=10 csv_match=True
[PASS] G4 inventory: inventory_24=True annotated=24
ALL GATES PASS
EXIT=0


## 2. Gate mechanics (what each assertion actually checks)

- **G1 file parity**: the set of `inventory.csv` file names vs the set of `svg/icons/*.svg` files - symmetric difference must be empty and both sides exactly 24. A file without an inventory row (or vice versa) fails.
- **G2 overflow**: for each of the three templates, a stress row of exactly 20 CJK characters (asserted) is run through the shrink-or-wrap rule; the per-line width math `per_line_chars * font_size <= usable_width` is asserted (door sign 170mm usable -> font 8.50, 1 line; meeting room 130mm -> 6.50, 1 line; workstation 74mm -> wrap to 2 lines, font 7.40). Three PNG screenshots (headless Edge, 3x viewport) are attached at screenshots/stress_1..3.
- **G3 batch match**: the 10 CSV rows produce plate_{room_no}.svg files; each plate's text content is compared to its CSV row field-by-field (room number, company name, optional pictogram marker `data-pictogram="<slug>"`).
- **G4 inventory annotations**: all 24 inventory rows carry `treatment` in {national_standard, relined} (per-row `gb_ref` cites GB/T 10001.1 / 10001.9 or `-` for original designs).

## 3. Regeneration and mutation self-check

Everything is regenerated from source scripts (no hand-edited outputs):

```
python tools/gen_icons.py        # 24 pictogram SVGs
python tools/gen_templates.py    # 3 templates + inventory.csv + batch_template.csv
python tools/gen_plates.py       # 10 batch plates + 3 stress plates + 3 screenshots
python tools/run_gates.py        # the four gates above
```

Mutation checks performed while developing (each restored afterwards):

- Renaming one icon file without touching the inventory -> G1 fails (non-empty symmetric difference).
- Removing the shrink-or-wrap rule (fixed font) -> the 20-char stress row overflows the workstation template (per-line width math fails) and G2 fails.
- Replacing one row's company name in the generator output -> G3 csv_match fails.
- Removing one treatment annotation -> G4 fails.
