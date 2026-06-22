from build123d import Box

from config import colors as c
from lib.geometry import colorize


def make_suspension_hard_stop():
    return colorize(Box(38.0, 18.0, 10.0), c.SAFETY_ORANGE)

