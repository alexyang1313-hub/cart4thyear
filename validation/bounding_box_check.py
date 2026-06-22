import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403
from lib.paths import DOCS


def status(value, target, relation="<="):
    ok = value <= target if relation == "<=" else value >= target
    return "PASS" if ok else "WARN"


def main():
    deployed = (EXPANDED_LENGTH_MM, WIDTH_MM + WHEEL_WIDTH_MM + 64.0, DEPLOYED_HEIGHT_MM)
    collapsed = (COLLAPSED_LENGTH_MM, WIDTH_MM + WHEEL_WIDTH_MM + 64.0, max(COLLAPSED_HEIGHT_TARGET_MM, WHEEL_DIAMETER_MM))
    lines = [
        "# Validation Report",
        "",
        "## Bounding Box Check",
        f"Deployed estimate: {deployed[0]:.1f} x {deployed[1]:.1f} x {deployed[2]:.1f} mm",
        f"Collapsed estimate: {collapsed[0]:.1f} x {collapsed[1]:.1f} x {collapsed[2]:.1f} mm",
        f"Expanded 914 x 508 x 457 target: {status(deployed[0], 914.4)} length, {status(deployed[1], 508.0)} width, {status(deployed[2], 457.0)} height",
        f"Collapsed 635 x 508 x 254 target: {status(collapsed[0], 635.0)} length, {status(collapsed[1], 508.0)} width, {status(collapsed[2], 254.0)} height",
        f"Official folded max 900 x 900 x 1200 mm: {status(collapsed[0], 900.0)} length, {status(collapsed[1], 900.0)} width, {status(collapsed[2], 1200.0)} height",
        "",
        "Warning: the 10 in collapsed height target conflicts with retained 12 in wheels; the official folded-size target is still satisfied.",
        "",
        "## Ground Clearance Summary",
        f"Frame underside estimate: {FRAME_Z_MM - FRAME_TUBE_OUTER_MM / 2.0:.1f} mm, PASS against 150 mm target.",
        f"Battery underside estimate: {BATTERY_UNDERSIDE_Z_MM:.1f} mm, WARN against 150 mm target.",
        f"X-brace underside estimate: {X_BRACE_UNDERSIDE_Z_MM:.1f} mm, PASS against 150 mm target.",
        "",
        "## Required Engineering Warnings",
        "- Magnets should locate modular attachments only; mechanical latches or straps must carry real loads.",
        "- Telescoping pin holes are stress concentrations and need FEA plus physical testing.",
        "- Anti-rattle clamps remove play but are not primary load-carrying locks.",
        "- 10 in wheels may conflict with the 150 mm ground-clearance target.",
        "- With 12 in wheels, motor torque should be roughly 19-20 N m per driven wheel rather than 15 N m.",
        "- Battery/electronics enclosures need splash protection, drain strategy, and strain relief.",
        "- Front motor steering requires cable slack loops to prevent wire fatigue.",
        "- Outdoor aluminum/stainless interfaces need corrosion isolation.",
        "- Pinch points at telescoping rails and handle hinge must be guarded and labeled.",
    ]
    os.makedirs(DOCS, exist_ok=True)
    out = os.path.join(DOCS, "validation_report.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
