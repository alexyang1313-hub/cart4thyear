import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.electrical.arduino_board import make_arduino_board
from parts.electrical.battery_enclosure import make_battery_enclosure
from parts.electrical.cable_channel import make_cable_channel
from parts.electrical.electronics_enclosure import make_electronics_enclosure
from parts.electrical.emergency_stop import make_emergency_stop
from parts.electrical.motor_controller import make_motor_controller
from parts.electrical.usb_dock_enclosure import make_usb_dock_enclosure
from parts.electrical.waterproof_grommet import make_waterproof_grommet


def make_electrical_layout_assembly():
    parts = [
        Pos(0, 0, BATTERY_CENTER_Z_MM) * make_battery_enclosure(),
        Pos(60.0, -WIDTH_MM / 2.0 + 72.0, FLOOR_Z_MM + 45.0) * make_electronics_enclosure(),
        Pos(60.0, -WIDTH_MM / 2.0 + 72.0, FLOOR_Z_MM + 82.0) * make_arduino_board(),
        Pos(-15.0, -WIDTH_MM / 2.0 + 72.0, FLOOR_Z_MM + 84.0) * make_motor_controller(),
        Pos(210.0, WIDTH_MM / 2.0 - 72.0, FLOOR_Z_MM + 35.0) * make_usb_dock_enclosure(),
        Pos(FRONT_AXLE_X_DEPLOYED_MM + 35.0, -62.0, FRAME_Z_MM + 86.0) * make_emergency_stop(),
        Pos(0, -WIDTH_MM / 2.0 + 28.0, FRAME_Z_MM + 34.0) * make_cable_channel(520.0),
    ]
    for x in (-130.0, 130.0, FRONT_AXLE_X_DEPLOYED_MM - 60.0):
        parts.append(Pos(x, -WIDTH_MM / 2.0 + 28.0, FRAME_Z_MM + 52.0) * make_waterproof_grommet())
    return named_compound(parts)


def build():
    return make_electrical_layout_assembly()
