import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.frame.central_frame import make_central_frame
from parts.frame.front_extension_frame import make_front_extension_frame
from parts.frame.locking_pin import make_locking_pin
from parts.frame.rear_extension_frame import make_rear_extension_frame
from parts.frame.body_telescoping_rail import make_body_rail_pair


def make_frame_collapsed():
    parts = [make_central_frame(), make_front_extension_frame(False), make_rear_extension_frame(False), make_body_rail_pair(False, False), make_body_rail_pair(False, True)]
    for x in (LOWER_RAIL_COLLAPSED_PIN_X_MM,):
        for y in (-FRAME_RAIL_Y_MM, FRAME_RAIL_Y_MM):
            parts.append(Pos(x, y, FRAME_Z_MM + 18.0) * make_locking_pin())
    return named_compound(parts)


def build():
    return make_frame_collapsed()
