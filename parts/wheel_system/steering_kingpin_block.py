from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, cyl_z


def make_steering_kingpin_block():
    block = Box(76.0, 58.0, 36.0) - cyl_z(8.0, 42.0)
    return colorize(block, c.DARK_ALUMINUM)

