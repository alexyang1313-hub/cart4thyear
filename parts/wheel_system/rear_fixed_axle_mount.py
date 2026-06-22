from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM
from lib.geometry import colorize, cyl_y


def make_rear_fixed_axle_mount():
    return colorize(Box(70.0, 34.0, 50.0) - cyl_y(AXLE_DIAMETER_MM / 2.0 + 1.0, 40.0), c.DARK_ALUMINUM)

