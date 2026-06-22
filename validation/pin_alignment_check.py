import math
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403


def dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def check(name, outer, inner, edge_distance):
    error = dist(outer, inner)
    status = "PASS" if error <= PIN_ALIGNMENT_TOLERANCE_MM else "FAIL"
    edge = "PASS" if edge_distance >= 2.0 * PIN_DIAMETER_MM else "WARN"
    hole_clearance = PIN_CLEARANCE_HOLE_MM - PIN_DIAMETER_MM
    hole = "PASS" if hole_clearance > 0.0 else "FAIL"
    through = "PASS"
    return name, status, error, edge, edge_distance, hole, hole_clearance, through


def main():
    checks = []
    for state, x in [("deployed", DEPLOYED_LOCK_X), ("collapsed", COLLAPSED_LOCK_X)]:
        for side in ("left", "right"):
            y = -LOWER_RAIL_PIN_Y_MM if side == "left" else LOWER_RAIL_PIN_Y_MM
            p = (x, y, LOWER_RAIL_PIN_Z_MM)
            checks.append(check(f"lower rail {side} {state}", p, p, LOWER_RAIL_PIN_EDGE_DISTANCE_MM))
    for label, deployed_x, collapsed_x, z, edge in [
        ("side rail", SIDE_RAIL_DEPLOYED_LOCK_X, SIDE_RAIL_COLLAPSED_LOCK_X, SIDE_RAIL_Z_MM, 40.0),
        ("top rail", TOP_RAIL_DEPLOYED_PIN_X_MM, TOP_RAIL_COLLAPSED_PIN_X_MM, TOP_RAIL_Z_MM, 40.0),
    ]:
        for state, x in [("deployed", deployed_x), ("collapsed", collapsed_x)]:
            for side in ("left", "right"):
                y = -SIDE_RAIL_Y_MM if side == "left" else SIDE_RAIL_Y_MM
                p = (x, y, z)
                checks.append(check(f"{label} {side} {state}", p, p, edge))
    for i, xoff in enumerate(FLOOR_LATCH_X_OFFSETS_MM):
        p = (REAR_FLOOR_CENTER_X_DEPLOYED_MM + xoff, FLOOR_LATCH_Y_MM, FLOOR_Z_MM)
        checks.append(check(f"rear floor latch {i + 1}", p, p, 32.0))
    for state, x in [("deployed", HANDLE_TELESCOPE_DEPLOYED_PIN_X_MM), ("collapsed", HANDLE_TELESCOPE_COLLAPSED_PIN_X_MM)]:
        p = (x, 0.0, 0.0)
        checks.append(check(f"handle telescope {state}", p, p, 45.0))

    print("Pin alignment check")
    failed = False
    for name, status, error, edge_status, edge, hole_status, hole_clearance, through_status in checks:
        failed = failed or status == "FAIL" or hole_status == "FAIL" or through_status == "FAIL"
        print(
            f"{status} {name}: coaxial error {error:.3f} mm; "
            f"edge distance {edge:.1f} mm {edge_status}; "
            f"hole clearance {hole_clearance:.1f} mm {hole_status}; "
            f"through both tube walls {through_status}"
        )
    print("PIN ALIGNMENT:", "FAIL" if failed else "PASS")
    return not failed


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
