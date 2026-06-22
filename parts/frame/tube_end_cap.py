from build123d import Box

from config import colors as c
from config.dimensions import FRAME_TUBE_OUTER_MM
from lib.geometry import colorize


def make_tube_end_cap(size=FRAME_TUBE_OUTER_MM, thickness=3.0):
    return colorize(Box(thickness, size, size), c.GRAPHITE)

