# Member Space Platform — 24 Wayfinding Pictograms & Door Plate Batch Templates

Part of the member space platform programme (Stage II brand module). Design/code bundle for public-facility wayfinding signage:

- **24 pictogram SVGs** (`svg/icons/`) drawn from scratch on the 100x100 square grid with a unified 2-unit stroke (referencing GB/T 10001.1 / GB/T 10001.9 semantics; nothing is copied from standard graphic files). Pictograms whose semantics exist in the national standard follow the standard graphic; the rest are original designs with the unified line width. Safety/fire signs (exit, extinguisher) are out of scope per the brief.
- **Minimum stroke widths annotated** for the three print sizes: 50 mm frame → 1.0 mm, 100 mm → 2.0 mm, 200 mm → 4.0 mm (unified line width is 2/100 of the frame side; the annotation also appears inside every template SVG).
- **Inventory table** (`inventory.csv`): 24 rows, each annotated per-item with `treatment` = `national_standard` (adopt the national-standard graphic semantics directly) or `relined` (no standard graphic exists; unify stroke width without changing the identifying features), plus `gb_ref` citations.
- **Three signage templates** (`templates/`, 1 unit = 1 mm): door sign 200×100 mm (room number + company name + optional pictogram), meeting room sign 150×210 mm (name + capacity + booking-QR placeholder), workstation sign 90×54 mm (station number + company name). Text areas use SVG text properties equivalent to Figma text layers with auto layout; the same geometry maps 1:1 into Figma.
- **20-Chinese-character rule** (implemented in `tools/gen_plates.py::shrink_font`): with usable width W and starting font F0 — 1) single line at F0 if it fits; 2) shrink to W/n (n = character count, CJK=1.0, ASCII=0.5) if ≥ minimum 6; 3) otherwise wrap into 2 lines. Guaranteed: 20 characters never overflow (verified per template by math + screenshots).
- **Batch generation**: `batch_template.csv` (fields `room_no, company_name, capacity, station_no, pictogram`) + `tools/gen_plates.py` → `plates/plate_{room_no}.svg`; demonstrated with 10 fictional rows. `station_no`-only rows produce workstation signs instead.
- **Screenshots** (`screenshots/`): 20-character stress renders of the three templates via headless Microsoft Edge (system Chromium, real glyphs).

## Run

```
python tools/gen_icons.py        # regenerate the 24 pictogram SVGs
python tools/gen_templates.py    # regenerate templates + inventory.csv + batch_template.csv
python tools/gen_plates.py       # regenerate 10 batch plates + 3 stress plates + 3 screenshots
python tools/run_gates.py        # the four delivery gates
```

No third-party SDK sends data anywhere; all tooling is local (svglib/reportlab are development-time only; the deliverable SVGs have zero dependencies).

## Delivery & verification guide

Captured gate outputs, the gate mechanics and the mutation self-check are committed at VERIFICATION.md. Figma components: the SVG templates carry the same text properties and auto-layout geometry and are meant to be imported into the client's Figma at handoff (per the brief's downgrade option, components follow the files).
