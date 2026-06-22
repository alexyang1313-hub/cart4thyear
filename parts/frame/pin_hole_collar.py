from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import PIN_CLEARANCE_HOLE_MM
from lib.geometry import colorize, cyl_y


def make_pin_hole_collar():
    collar = Box(30.0, 5.0, 24.0) - cyl_y(PIN_CLEARANCE_HOLE_MM / 2.0, 7.0)
    return colorize(collar, c.STAINLESS)

