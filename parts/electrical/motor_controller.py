from build123d import Box

from config import colors as c
from lib.geometry import colorize


def make_motor_controller():
    return colorize(Box(80.0, 46.0, 24.0), c.GRAPHITE)
