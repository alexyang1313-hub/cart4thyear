from config import colors as c
from lib.geometry import colorize, cyl_y


def make_power_knob():
    return colorize(cyl_y(8.0, 6.0), c.SAFETY_ORANGE)

