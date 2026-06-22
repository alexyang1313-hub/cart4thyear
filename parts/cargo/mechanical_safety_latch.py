from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize


def make_mechanical_safety_latch():
    return colorize(Compound(children=[Box(36.0, 10.0, 10.0), Pos(16.0, 0, 8.0) * Box(12.0, 8.0, 20.0)]), c.SAFETY_ORANGE)

