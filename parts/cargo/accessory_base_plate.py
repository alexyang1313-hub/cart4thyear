from build123d import Box

from config import colors as c
from lib.geometry import colorize


def make_accessory_base_plate(length=230.0, width=170.0):
    return colorize(Box(length, width, 8.0), c.DARK_ALUMINUM)

