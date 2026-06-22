import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403


def main():
    print("Ground clearance check")
    items = [
        ("frame", FRAME_Z_MM - FRAME_TUBE_OUTER_MM / 2.0),
        ("battery", BATTERY_UNDERSIDE_Z_MM),
        ("x-brace", X_BRACE_UNDERSIDE_Z_MM),
        ("suspension pivot bracket", FRAME_Z_MM - PIVOT_BRACKET_DROP_MM - 24.0),
        ("front motor torque arm", WHEEL_CENTER_Z_MM + 30.0 - 9.0),
        ("rear floor latch", FLOOR_Z_MM + FLOOR_PLATE_THICKNESS_MM / 2.0),
    ]
    for name, value in items:
        print(f"{name} underside: {value:.1f} mm")
        print(f"{name}: {'PASS' if value >= GROUND_CLEARANCE_TARGET_MM else 'WARN'}")


if __name__ == "__main__":
    main()
