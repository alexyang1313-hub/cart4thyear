from config import colors as c
from config.dimensions import WHEEL_DIAMETER_MM, WHEEL_WIDTH_MM
from lib.geometry import colorize, cyl_y


def make_tire(diameter=None, width=None):
    return colorize(cyl_y((diameter or WHEEL_DIAMETER_MM) / 2.0, width or WHEEL_WIDTH_MM), c.BLACK_RUBBER)
