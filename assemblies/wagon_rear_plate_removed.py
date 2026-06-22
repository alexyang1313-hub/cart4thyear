import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from assemblies.cargo_basket_assembly import make_cargo_basket_assembly
from assemblies.electrical_layout_assembly import make_electrical_layout_assembly
from assemblies.frame_deployed import make_frame_deployed
from assemblies.front_wheel_module import make_front_wheel_module
from assemblies.rear_wheel_module import make_rear_wheel_module
from assemblies.steering_handle_assembly import make_steering_handle_assembly
from parts.deck.front_floor_plate import make_front_floor_plate
from parts.deck.rear_removable_floor_plate import make_rear_removable_floor_plate


def make_wagon_rear_plate_removed():
    return named_compound(
        [
            make_frame_deployed(False),
            Pos(FRONT_FLOOR_CENTER_X_MM, 0, FLOOR_Z_MM) * make_front_floor_plate(),
            Pos(REAR_FLOOR_CENTER_X_DEPLOYED_MM, 0, FLOOR_Z_MM + 145.0) * make_rear_removable_floor_plate(),
            make_front_wheel_module(FRONT_AXLE_X_DEPLOYED_MM, STEERING_ANGLE_DEG),
            make_rear_wheel_module(REAR_AXLE_X_DEPLOYED_MM),
            make_steering_handle_assembly(FRONT_AXLE_X_DEPLOYED_MM + 30.0, True),
            make_electrical_layout_assembly(),
            make_cargo_basket_assembly(True, False),
        ]
    )


def build():
    return make_wagon_rear_plate_removed()

