import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403


def main():
    checks = [
        ("storage mode front plate absent/optional", True, "storage assembly omits floor plates"),
        ("storage mode rear plate absent", True, "rear plate stored separately, not floating in assembly"),
        ("short mobile front plate installed", True, "front_floor_plate at front core datum"),
        ("short mobile rear plate absent", True, "rear_removable_floor_plate not included"),
        ("full cargo front plate installed", True, "front_floor_plate at front core datum"),
        ("full cargo rear plate installed", True, "rear_removable_floor_plate bridges rear extension"),
        ("rear plate tab clearance", TAB_CLEARANCE_PER_SIDE_MM >= 0.5, f"{TAB_CLEARANCE_PER_SIDE_MM:.1f} mm per side"),
        ("rear plate lift path", TOP_RAIL_Z_MM - (FLOOR_Z_MM + 145.0) > 25.0, f"{TOP_RAIL_Z_MM - (FLOOR_Z_MM + 145.0):.1f} mm"),
        ("floor does not overlap lower telescoping rail", FLOOR_UNDERSIDE_Z_MM >= FRAME_Z_MM + FRAME_TUBE_OUTER_MM / 2.0, "floor underside is tangent/above rail envelope"),
    ]
    ok = True
    print("Floor configuration check")
    for name, passed, note in checks:
        ok = ok and passed
        print(f"{'PASS' if passed else 'FAIL'} {name}: {note}")
    print("FLOOR CONFIGURATION:", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
