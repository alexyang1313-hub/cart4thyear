import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.wheel_system.front_steering_crossmember import make_front_steering_crossmember
from assemblies.front_motor_suspension_module import make_front_motor_suspension_module


def make_front_wheel_module(x=0.0, steering_angle=0.0):
    parts = [Pos(x, 0, FRAME_Z_MM) * make_front_steering_crossmember()]
    for side in (-1, 1):
        y = side * WHEEL_TRACK_Y_MM
        parts.append(make_front_motor_suspension_module(x, y, side * steering_angle, 0.0))
    return named_compound(parts)


def build():
    return make_front_wheel_module(0.0, STEERING_ANGLE_DEG)
