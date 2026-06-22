import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403


def main():
    print("Suspension clearance check")
    wheel_to_fender = WHEEL_FENDER_CLEARANCE_MM
    bump_frame_clearance = FRAME_Z_MM - (WHEEL_CENTER_Z_MM + SUSPENSION_BUMP_MM - WHEEL_DIAMETER_MM / 2.0)
    arm_floor_clearance = FLOOR_UNDERSIDE_Z_MM - (FRAME_Z_MM - PIVOT_BRACKET_DROP_MM + 20.0)
    cable_clearance = MOTOR_CABLE_LOOP_RADIUS_MM - WHEEL_WIDTH_MM / 2.0
    battery_clearance = BATTERY_UNDERSIDE_Z_MM - GROUND_CLEARANCE_TARGET_MM
    checks = [
        ("wheel-fender radial/lateral clearance", wheel_to_fender >= 10.0, wheel_to_fender),
        ("full bump wheel/frame clearance", bump_frame_clearance >= SUSPENSION_STEERING_CLEARANCE_MM, bump_frame_clearance),
        ("suspension arm/floor clearance", arm_floor_clearance >= SUSPENSION_STEERING_CLEARANCE_MM, arm_floor_clearance),
        ("motor cable loop clearance", cable_clearance >= 0.0, cable_clearance),
        ("battery ground-clearance envelope", battery_clearance >= 0.0, battery_clearance),
    ]
    ok = True
    for name, passed, value in checks:
        status = "PASS" if passed else "WARN"
        ok = ok and passed
        print(f"{status} {name}: {value:.1f} mm")
    print("SUSPENSION CLEARANCE:", "PASS" if ok else "WARN")
    return ok


if __name__ == "__main__":
    main()

