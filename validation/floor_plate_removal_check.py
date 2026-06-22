import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403


def main():
    print("Floor plate removal check")
    lift_clearance = TOP_RAIL_Z_MM - (FLOOR_Z_MM + 145.0)
    tab_clearance = TAB_CLEARANCE_PER_SIDE_MM
    xbrace_battery_clearance = X_BRACE_UNDERSIDE_Z_MM - (BATTERY_CENTER_Z_MM + BATTERY_ENCLOSURE_HEIGHT_MM / 2.0)
    storage_height = REAR_FLOOR_STORED_Z_MM + FLOOR_PLATE_THICKNESS_MM / 2.0
    checks = [
        ("rear plate lift path below top rails", lift_clearance > 25.0, lift_clearance),
        ("tab side clearance", tab_clearance >= 0.5, tab_clearance),
        ("latch hand access", FLOOR_LATCH_Y_MM < FLOOR_WIDTH_MM / 2.0 - 20.0, FLOOR_WIDTH_MM / 2.0 - FLOOR_LATCH_Y_MM),
        ("X-brace to battery/enclosure clearance", xbrace_battery_clearance >= ENCLOSURE_CLEARANCE_MM, xbrace_battery_clearance),
        ("stored rear plate below top rail envelope", storage_height < TOP_RAIL_Z_MM, TOP_RAIL_Z_MM - storage_height),
    ]
    ok = True
    for name, passed, value in checks:
        status = "PASS" if passed else "WARN"
        ok = ok and passed
        print(f"{status} {name}: {value:.1f} mm")
    print("FLOOR PLATE REMOVAL:", "PASS" if ok else "WARN")
    return ok


if __name__ == "__main__":
    main()

