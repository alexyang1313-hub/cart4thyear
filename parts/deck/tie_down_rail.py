from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize


def make_tie_down_rail(length=300.0):
    rail = Box(length, 14.0, 8.0)
    for x in (-length / 3.0, 0.0, length / 3.0):
        rail = rail - Pos(x, 0, 0) * Box(34.0, 16.0, 10.0)
    return colorize(rail, c.DARK_ALUMINUM)

