from config import colors as c
from config.dimensions import HANDLE_GRIP_WIDTH_MM
from lib.geometry import colorize, cyl_y


def make_grip():
    return colorize(cyl_y(13.0, HANDLE_GRIP_WIDTH_MM), c.BLACK_RUBBER)

