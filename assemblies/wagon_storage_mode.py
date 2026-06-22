import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, named_compound
from assemblies.electrical_layout_assembly import make_electrical_layout_assembly
from assemblies.frame_collapsed import make_frame_collapsed
from assemblies.front_wheel_module import make_front_wheel_module
from assemblies.rear_wheel_module import make_rear_wheel_module
from assemblies.steering_handle_assembly import make_steering_handle_assembly


def make_storage_bounding_box():
    return colorize(
        Pos(0, 0, max(COLLAPSED_HEIGHT_TARGET_MM, WHEEL_DIAMETER_MM) / 2.0)
        * (
            Box(COLLAPSED_LENGTH_MM, WIDTH_MM + WHEEL_WIDTH_MM + 64.0, max(COLLAPSED_HEIGHT_TARGET_MM, WHEEL_DIAMETER_MM))
            - Box(COLLAPSED_LENGTH_MM - 4.0, WIDTH_MM + WHEEL_WIDTH_MM + 60.0, max(COLLAPSED_HEIGHT_TARGET_MM, WHEEL_DIAMETER_MM) - 4.0)
        ),
        c.SAFETY_ORANGE,
    )


def make_wagon_storage_mode():
    return named_compound(
        [
            make_frame_collapsed(),
            make_front_wheel_module(FRONT_AXLE_X_COLLAPSED_MM, 0.0),
            make_rear_wheel_module(REAR_AXLE_X_COLLAPSED_MM),
            make_steering_handle_assembly(FRONT_AXLE_X_COLLAPSED_MM + 30.0, False),
            make_electrical_layout_assembly(),
            make_storage_bounding_box(),
        ]
    )


def build():
    return make_wagon_storage_mode()

