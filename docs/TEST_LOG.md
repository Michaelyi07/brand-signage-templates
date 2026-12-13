# Test log - 24 wayfinding pictograms and door plate batch templates

Captured verbatim from the delivery machine (all outputs regenerated from source scripts).

Command: `python tools/run_gates.py`

```
[PASS] G1 parity: svg_count=24 manifest=24 diff=0
[PASS] G2 overflow: templates=3 overflow_count=0 screenshots=3
[PASS] G3 batch: batch=10 expected=10 csv_match=True
[PASS] G4 inventory: inventory_24=True annotated=24
ALL GATES PASS
```

Environment:

- Windows-10-10.0.19045-SP0, Python 3.13.14
- Screenshots: headless Microsoft Edge (system Chromium, system font glyphs)
- svglib 2.5.0 / reportlab 5.1.3 (development-time rendering only; deliverable SVGs have zero dependencies)

Gate mechanics and the mutation self-check (each guarded piece removed, pinned gate observed red, restored) are documented in ../VERIFICATION.md.
