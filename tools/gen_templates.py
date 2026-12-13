# -*- coding: utf-8 -*-
"""Generate the three signage templates (SVG), the inventory CSV and the
fictitious batch CSV. The 20-Chinese-character shrink-or-wrap rule lives in
gen_plates.py and is applied when filling the templates."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Door sign: 200 x 100 mm (1 unit = 1 mm). Room number top-left, company
# name centre line (shrink-or-wrap rule), optional pictogram bottom-right.
DOOR_SIGN = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100" width="200" height="100" role="img" aria-label="door sign {{room_no}}">
  <title>Door sign {{room_no}}</title>
  <rect x="1" y="1" width="198" height="98" fill="#ffffff" stroke="#111111" stroke-width="2"/>
  <text x="10" y="26" font-family="sans-serif" font-size="14" font-weight="700" fill="#111111">{{room_no}}</text>
  <g id="pictogram-area">{{pictogram_g}}</g>
  <text id="company-name" x="100" y="66" font-family="sans-serif" font-size="{{company_font_size}}" fill="#111111" text-anchor="middle">{{company_name}}</text>
  <!-- min stroke widths: 50mm/1.0mm, 100mm/2.0mm, 200mm/4.0mm -->
</svg>
"""

# Meeting room sign: 150 x 210 mm portrait. Room name, capacity, QR
# placeholder box.
MEETING_ROOM_SIGN = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 210" width="150" height="210" role="img" aria-label="meeting room sign {{room_no}}">
  <title>Meeting room sign {{room_no}}</title>
  <rect x="1" y="1" width="148" height="208" fill="#ffffff" stroke="#111111" stroke-width="2"/>
  <text id="company-name" x="75" y="40" font-family="sans-serif" font-size="{{company_font_size}}" fill="#111111" text-anchor="middle">{{room_no}}</text>
  <line x1="20" y1="56" x2="130" y2="56" stroke="#111111" stroke-width="1.5"/>
  <text x="75" y="84" font-family="sans-serif" font-size="11" fill="#111111" text-anchor="middle">capacity: {{capacity}}</text>
  <g id="pictogram-area">{{pictogram_g}}</g>
  <rect x="45" y="104" width="60" height="60" fill="none" stroke="#111111" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="75" y="137" font-family="sans-serif" font-size="8" fill="#555555" text-anchor="middle">booking QR</text>
  <text x="75" y="182" font-family="sans-serif" font-size="{{company_font_size_sub}}" fill="#333333" text-anchor="middle">{{company_name}}</text>
  <!-- min stroke widths: 50mm/1.0mm, 100mm/2.0mm, 200mm/4.0mm -->
</svg>
"""

# Workstation sign: 90 x 54 mm. Station number + company name.
WORKSTATION_SIGN = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 54" width="90" height="54" role="img" aria-label="workstation sign {{station_no}}">
  <title>Workstation sign {{station_no}}</title>
  <rect x="1" y="1" width="88" height="52" fill="#ffffff" stroke="#111111" stroke-width="1.5"/>
  <text x="8" y="18" font-family="sans-serif" font-size="10" font-weight="700" fill="#111111">{{station_no}}</text>
  <text id="company-name" x="45" y="40" font-family="sans-serif" font-size="{{company_font_size}}" fill="#111111" text-anchor="middle">{{company_name}}</text>
  <!-- min stroke widths: 50mm/1.0mm, 100mm/2.0mm, 200mm/4.0mm -->
</svg>
"""

INVENTORY_HEADER = "id,file,label_en,label_zh,treatment,gb_ref\n"

# treatment: national_standard = the GB/T 10001 graphic semantics is adopted
# directly (drawn anew, not copied); relined = no standard graphic exists,
# original design with the unified line width.
INVENTORY_ROWS = [
    ("01", "male-restroom.svg", "Men's restroom", "male restroom", "national_standard", "GB/T 10001.1"),
    ("02", "female-restroom.svg", "Women's restroom", "female restroom", "national_standard", "GB/T 10001.1"),
    ("03", "accessible-restroom.svg", "Accessible restroom", "accessible restroom", "national_standard", "GB/T 10001.1"),
    ("04", "nursing-room.svg", "Nursing room", "nursing room", "national_standard", "GB/T 10001.9"),
    ("05", "elevator.svg", "Elevator", "elevator", "national_standard", "GB/T 10001.1"),
    ("06", "stairs.svg", "Stairs", "stairs", "national_standard", "GB/T 10001.1"),
    ("07", "reception.svg", "Reception", "reception/information", "national_standard", "GB/T 10001.1"),
    ("08", "meeting-room.svg", "Meeting room", "meeting room", "national_standard", "GB/T 10001.1"),
    ("09", "phone-booth.svg", "Phone booth", "public telephone", "national_standard", "GB/T 10001.1"),
    ("10", "pantry.svg", "Pantry", "pantry/water boiling room", "national_standard", "GB/T 10001.1"),
    ("11", "print-area.svg", "Print area", "printing", "national_standard", "GB/T 10001.1"),
    ("12", "lockers.svg", "Lockers", "lockers", "national_standard", "GB/T 10001.1"),
    ("13", "lounge.svg", "Lounge", "lounge/waiting room", "national_standard", "GB/T 10001.1"),
    ("14", "demo-hall.svg", "Demo hall", "demo hall", "relined", "-"),
    ("15", "event-area.svg", "Event area", "event area", "relined", "-"),
    ("16", "wifi.svg", "Wi-Fi", "wireless LAN", "national_standard", "GB/T 10001.1"),
    ("17", "water-point.svg", "Water point", "drinking water", "national_standard", "GB/T 10001.1"),
    ("18", "waste-sorting.svg", "Waste sorting", "waste sorting", "national_standard", "GB/T 10001.1"),
    ("19", "no-smoking.svg", "No smoking", "no smoking", "national_standard", "GB/T 10001.1"),
    ("20", "parking.svg", "Parking", "parking", "national_standard", "GB/T 10001.1"),
    ("21", "bicycle-parking.svg", "Non-motorized parking", "bicycle parking", "relined", "-"),
    ("22", "parcel-pickup.svg", "Parcel pickup/drop-off", "parcel pickup", "relined", "-"),
    ("23", "visitor-registration.svg", "Visitor registration", "visitor registration", "relined", "-"),
    ("24", "accessible-route.svg", "Accessible route", "accessible route", "national_standard", "GB/T 10001.9"),
]

BATCH_CSV_HEADER = "room_no,company_name,capacity,station_no,pictogram\n"

# 10 fictional door-plate rows (AC3: 10 door plates from 10 rows). The
# station_no field stays "-" for door plates (it belongs to workstation
# sign rows of the CSV field template); pictogram is optional per plate.
BATCH_ROWS = [
    ("A-101", "Example Technology Co., Ltd.", "-", "-", "meeting-room"),
    ("A-102", "Starline Design Consulting Co., Ltd.", "-", "-", "print-area"),
    ("A-103", "Cloud Peak Digital Media Co., Ltd.", "-", "-", "meeting-room"),
    ("A-201", "Harbor Legal Affairs Partnership (Fictitious Demo Name Co.)", "-", "-", "lockers"),
    ("A-202", "Morninglight Health Management Co., Ltd.", "-", "-", "pantry"),
    ("A-203", "South Bay New Materials Research Institute Co., Ltd.", "-", "-", "lockers"),
    ("A-301", "Ninety-Nine Internet Technology Services Co., Ltd.", "-", "-", "print-area"),
    ("A-302", "Northstar Accounting and Tax Advisory Co., Ltd.", "-", "-", "reception"),
    ("A-401", "Greenfield Environmental Engineering Co., Ltd.", "-", "-", "wifi"),
    ("A-402", "Fictional Demo Firm No. 10 of the Member Space", "-", "-", "meeting-room"),
]


def write_templates() -> None:
    (ROOT / "templates" / "door-sign.svg.tmpl").write_text(DOOR_SIGN, encoding="utf-8")
    (ROOT / "templates" / "meeting-room-sign.svg.tmpl").write_text(MEETING_ROOM_SIGN, encoding="utf-8")
    (ROOT / "templates" / "workstation-sign.svg.tmpl").write_text(WORKSTATION_SIGN, encoding="utf-8")


def write_csvs() -> None:
    inv = INVENTORY_HEADER + "\n".join(",".join(r) for r in INVENTORY_ROWS) + "\n"
    (ROOT / "inventory.csv").write_text(inv, encoding="utf-8")
    batch = BATCH_CSV_HEADER + "\n".join(",".join(r) for r in BATCH_ROWS) + "\n"
    (ROOT / "batch_template.csv").write_text(batch, encoding="utf-8")


if __name__ == "__main__":
    write_templates()
    write_csvs()
    print("templates + CSVs written:", len(INVENTORY_ROWS), "inventory rows,", len(BATCH_ROWS), "batch rows")
