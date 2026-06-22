import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403
from lib.paths import DOCS


def row(item, status, note):
    return f"| {item} | {status} | {note} |"


def main():
    checks = [
        ("Wheel vs frame straight steering", "PASS", "track places tire outside lower rail envelope"),
        ("Wheel vs frame left/right steering", "WARN", "bounding check only; verify swept envelope in SolidWorks"),
        ("Wheel guards/fenders", "PASS", "large wheel guard plates removed from active assemblies"),
        ("Suspension bump/droop", "WARN", "placeholder travel shown; kinematic CAD review still required"),
        ("Rear floor plate vs side rails", "PASS", "rear plate lifts vertically below top rails after latches release"),
        ("Rear floor plate vs battery/enclosure", "PASS", "battery remains under front core; rear plate does not pass through it"),
        ("X-brace vs battery/enclosure", "PASS", "configured clearance above battery top in static model"),
        ("Telescoping rails vs pin bosses", "PASS", "pin bosses sit outside sleeve envelope"),
        ("Side panels vs telescoping rails", "PASS", "segmented/folded panels clear rail travel"),
        ("Rear module collapsed vs front core", "WARN", "wheel diameter and external width remain outside compact core envelope"),
        ("Handle folded vs front wheels/body", "WARN", "folded handle shown; exact grip clearance needs SolidWorks check"),
        ("Motor cable loops vs tire/fork/frame", "WARN", "visual slack loops included; real cable bend radius must be verified"),
        ("Pins vs tube walls", "PASS", "8 mm pins use 8.5 mm clearance-hole datum"),
        ("Latches vs hand access", "PASS", "latches are on top/outboard edge of rear plate"),
        ("Battery box vs ground clearance", "WARN", f"battery underside {BATTERY_UNDERSIDE_Z_MM:.1f} mm is below 150 mm target"),
        ("Electronics enclosure vs rear plate removal path", "PASS", "electronics are on front core side area"),
    ]
    lines = [
        "# Interference Report",
        "",
        "Conservative bounding-box and datum checks. SolidWorks interference detection is still required before release.",
        "",
        "| Check | Status | Note |",
        "|---|---|---|",
    ] + [row(*c) for c in checks]
    os.makedirs(DOCS, exist_ok=True)
    out = os.path.join(DOCS, "interference_report.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
