from config import colors as c
from config.dimensions import HANDLE_DEPLOYED_LENGTH_MM, HANDLE_TUBE_OUTER_MM
from lib.geometry import colorize, tube_x


def make_telescoping_handle_upper(length=HANDLE_DEPLOYED_LENGTH_MM * 0.45):
    return colorize(tube_x(length, HANDLE_TUBE_OUTER_MM - 6.0, 1.8), c.ALUMINUM)

