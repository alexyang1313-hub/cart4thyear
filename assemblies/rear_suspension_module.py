import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.wheel_system.elastomer_bump_stop import make_elastomer_bump_stop
from parts.wheel_system.rear_idler_wheel import make_rear_idler_wheel
from parts.wheel_system.spring_damper import make_spring_damper
from parts.wheel_system.suspension_hard_stop import make_suspension_hard_stop
from parts.wheel_system.suspension_pivot_bracket import make_suspension_pivot_bracket
from parts.wheel_system.trailing_arm import make_trailing_arm


def make_rear_suspension_module(x=0.0, y=0.0, bump_mm=0.0):
    wheel_z = WHEEL_CENTER_Z_MM + bump_mm
    parts = [
        Pos(x + TRAILING_ARM_LENGTH_MM / 2.0, y, FRAME_Z_MM - PIVOT_BRACKET_DROP_MM) * make_suspension_pivot_bracket(),
        Pos(x + TRAILING_ARM_LENGTH_MM / 4.0, y, wheel_z + 5.0) * make_trailing_arm(),
        Pos(x, y, wheel_z) * make_rear_idler_wheel(),
        Pos(x + 34.0, y, FRAME_Z_MM + 10.0) * Rot(0, -22, 0) * make_spring_damper(),
        Pos(x + 68.0, y, FRAME_Z_MM - 18.0) * make_elastomer_bump_stop(),
        Pos(x + 104.0, y, FRAME_Z_MM - 30.0) * make_suspension_hard_stop(),
    ]
    return named_compound(parts)


def build():
    return make_rear_suspension_module()
