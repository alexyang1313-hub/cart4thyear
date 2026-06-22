import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from assemblies.rear_suspension_module import make_rear_suspension_module


def make_rear_wheel_module(x=0.0):
    parts = []
    for side in (-1, 1):
        y = side * WHEEL_TRACK_Y_MM
        parts.append(make_rear_suspension_module(x, y, 0.0))
    return named_compound(parts)


def build():
    return make_rear_wheel_module(0.0)
