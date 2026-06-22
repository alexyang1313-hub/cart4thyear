from config import colors as c
from config.dimensions import HANDLE_COLLAPSED_LENGTH_MM, HANDLE_TUBE_OUTER_MM
from lib.geometry import colorize, tube_x


def make_telescoping_handle_lower(length=HANDLE_COLLAPSED_LENGTH_MM):
    return colorize(tube_x(length, HANDLE_TUBE_OUTER_MM, 2.0), c.DARK_ALUMINUM)

