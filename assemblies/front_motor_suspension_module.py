import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.wheel_system.elastomer_bump_stop import make_elastomer_bump_stop
from parts.wheel_system.front_hub_motor_wheel import make_front_hub_motor_wheel
from parts.wheel_system.front_steering_fork_motorized import make_front_steering_fork_motorized
from parts.wheel_system.spring_damper import make_spring_damper
from parts.wheel_system.steering_kingpin_block import make_steering_kingpin_block
from parts.wheel_system.suspension_hard_stop import make_suspension_hard_stop
from parts.wheel_system.suspension_pivot_bracket import make_suspension_pivot_bracket


def make_front_motor_suspension_module(x=0.0, y=0.0, steering_angle=0.0, bump_mm=0.0):
    wheel_z = WHEEL_CENTER_Z_MM + bump_mm
    steer = Rot(0, 0, steering_angle)
    parts = [
        Pos(x, y, FRAME_Z_MM + 38.0) * make_steering_kingpin_block(),
        Pos(x, y, FRAME_Z_MM - PIVOT_BRACKET_DROP_MM) * make_suspension_pivot_bracket(),
        Pos(x, y, wheel_z) * steer * make_front_hub_motor_wheel(),
        Pos(x, y, wheel_z) * steer * make_front_steering_fork_motorized(),
        Pos(x + 22.0, y, FRAME_Z_MM + 26.0) * Rot(0, 18, 0) * make_spring_damper(),
        Pos(x - 38.0, y, FRAME_Z_MM - 14.0) * make_elastomer_bump_stop(),
        Pos(x + 48.0, y, FRAME_Z_MM - 28.0) * make_suspension_hard_stop(),
    ]
    return named_compound(parts)


def build():
    return make_front_motor_suspension_module(0.0, 0.0, STEERING_ANGLE_DEG)
