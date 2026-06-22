from build123d import Box

from config import colors as c
from lib.geometry import colorize


def make_trigger():
    return colorize(Box(10.0, 5.0, 22.0), c.SAFETY_ORANGE)

