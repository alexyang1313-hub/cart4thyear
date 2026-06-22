import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from lib.paths import DOCS


def main():
    text = """# Load Case Notes

Use the CAD geometry as setup geometry only; no FEA result is claimed here.

- Payload: 80 lb distributed on the floor plate and accessory contact zones.
- Conceptual factor: 1.5x for sanity load case.
- Supports: wheel contact patches or axle/fork mount interfaces.
- Deflection target: frame, handle, and motor mounts below 11 mm at rated load.
- Review stress concentrations at telescoping pin holes, crossmember joints, steering kingpin, motor mounts, handle hinge, floor plate tabs, and X-brace bolted joints.
- Include side-slope stability at 20 degrees and slope climb at 20 degrees in system-level review.
"""
    os.makedirs(DOCS, exist_ok=True)
    out = os.path.join(DOCS, "load_case_notes.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

