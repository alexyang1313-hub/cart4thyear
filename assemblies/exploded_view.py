import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from assemblies.cargo_basket_assembly import make_cargo_basket_assembly
from assemblies.electrical_layout_assembly import make_electrical_layout_assembly
from assemblies.front_wheel_module import make_front_wheel_module
from assemblies.rear_wheel_module import make_rear_wheel_module
from assemblies.steering_handle_assembly import make_steering_handle_assembly
from parts.deck.front_floor_plate import make_front_floor_plate
from parts.deck.rear_removable_floor_plate import make_rear_removable_floor_plate
from parts.frame.central_frame import make_central_frame
from parts.frame.front_extension_frame import make_front_extension_frame
from parts.frame.rear_extension_frame import make_rear_extension_frame


def make_exploded_view():
    return named_compound(
        [
            make_central_frame(),
            Pos(360.0, 0, 70.0) * make_front_extension_frame(True),
            Pos(-360.0, 0, 70.0) * make_rear_extension_frame(True),
            Pos(130.0, -90.0, 210.0) * make_front_floor_plate(),
            Pos(-190.0, 90.0, 210.0) * make_rear_removable_floor_plate(),
            Pos(500.0, 0, 0) * make_front_wheel_module(0.0, STEERING_ANGLE_DEG),
            Pos(-500.0, 0, 0) * make_rear_wheel_module(0.0),
            Pos(560.0, -240.0, 120.0) * make_steering_handle_assembly(0.0, True),
            Pos(0, -430.0, 40.0) * make_electrical_layout_assembly(),
            Pos(0, 430.0, 20.0) * make_cargo_basket_assembly(True, True),
        ]
    )


def build():
    return make_exploded_view()
