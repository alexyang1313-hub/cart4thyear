from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import FLOOR_PLATE_TAB_DEPTH_MM, FLOOR_PLATE_TAB_WIDTH_MM
from lib.geometry import colorize


def make_floor_tab_socket():
    body = Box(FLOOR_PLATE_TAB_WIDTH_MM + 12.0, 20.0, 8.0)
    slot = Pos(0, 0, 1.0) * Box(FLOOR_PLATE_TAB_WIDTH_MM + 2.0, FLOOR_PLATE_TAB_DEPTH_MM + 2.0, 8.0)
    return colorize(body - slot, c.DARK_ALUMINUM)

