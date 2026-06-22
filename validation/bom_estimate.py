import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from lib.paths import DOCS


ROWS = [
    ("6061-T6 square tube 32 mm OD", "~4.2 m", "$90-160 CAD"),
    ("6061-T6 square tube 25 mm OD slider", "~1.8 m", "$40-90 CAD"),
    ("3-4 mm aluminum sheet floor", "~0.35 m^2", "$80-160 CAD"),
    ("12 in all-terrain wheels", "4", "$160-280 CAD"),
    ("Front hub motors/controllers", "2", "$250-420 CAD"),
    ("36 V battery >250 W capable", "1", "$180-320 CAD"),
    ("Arduino/control electronics", "1 set", "$40-90 CAD"),
    ("ABS/polycarbonate enclosures", "3", "$50-120 CAD"),
    ("Pins, latches, thumb screws, fasteners", "1 lot", "$90-180 CAD"),
    ("Fabric panels/webbing/straps", "1 lot", "$40-100 CAD"),
    ("Magnetic locator mounts", "12+", "$25-70 CAD"),
]


def main():
    lines = ["# BOM Estimate", "", "| Item | Qty | Cost range |", "|---|---:|---:|"]
    lines += [f"| {a} | {b} | {c} |" for a, b, c in ROWS]
    lines += ["", "Budget risk: powered wheel and battery selection dominate cost; keep custom machining minimal to stay under $1200 CAD."]
    os.makedirs(DOCS, exist_ok=True)
    out = os.path.join(DOCS, "bom.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

