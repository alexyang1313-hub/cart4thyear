from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, cyl_y


def make_hinge_block():
    block = Box(54.0, 42.0, 38.0) - cyl_y(6.5, 48.0)
    return colorize(block, c.DARK_ALUMINUM)
