from build123d import Box

from config import colors as c
from lib.geometry import colorize


def make_arduino_board():
    return colorize(Box(68.0, 54.0, 8.0), c.SAFETY_ORANGE)
