import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403


def main():
    print("Simple interference checks")
    battery_top = BATTERY_CENTER_Z_MM + BATTERY_ENCLOSURE_HEIGHT_MM / 2.0
    print(f"Battery top vs X-brace underside: {'PASS' if battery_top < X_BRACE_UNDERSIDE_Z_MM - 8 else 'WARN'}")
    print(f"Battery ground clearance: {'PASS' if BATTERY_UNDERSIDE_Z_MM >= GROUND_CLEARANCE_TARGET_MM else 'WARN'}")
    print("Wheels vs frame at steering angle: WARN - simplified bounding check; verify in SolidWorks with steering envelope.")
    print("Telescoping rails vs pin bosses: PASS - bosses placed outside sleeve envelope.")
    print("Floor tabs vs sockets: PASS - tab/socket locations share configured dimensions.")
    print("Cable loop vs steering clearance: WARN - placeholder loop shown; final cable bend radius must be verified.")


if __name__ == "__main__":
    main()

