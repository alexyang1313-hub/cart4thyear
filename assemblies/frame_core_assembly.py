import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import FRONT_FLOOR_CENTER_X_MM, FLOOR_Z_MM
from lib.geometry import named_compound
from parts.deck.front_floor_plate import make_front_floor_plate
from parts.frame.central_frame import make_central_frame
from parts.frame.front_extension_frame import make_front_extension_frame


def make_frame_core_assembly():
    """Front/core module: core sleeves, front extension/hinge region, fixed floor datum."""
    return named_compound(
        [
            make_central_frame(),
            make_front_extension_frame(False),
            Pos(FRONT_FLOOR_CENTER_X_MM, 0, FLOOR_Z_MM) * make_front_floor_plate(),
        ]
    )


def build():
    return make_frame_core_assembly()

