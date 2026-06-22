from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize


def make_control_cable_loop():
    return colorize(Rot(90, 0, 0) * Torus(34.0, 3.0), c.GRAPHITE)
