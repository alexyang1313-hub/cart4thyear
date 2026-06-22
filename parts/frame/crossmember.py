from config import colors as c
from config.dimensions import CROSSMEMBER_TUBE_OUTER_MM, FRAME_TUBE_WALL_MM, WIDTH_MM
from lib.geometry import colorize, tube_y


def make_crossmember(length=WIDTH_MM):
    return colorize(tube_y(length, CROSSMEMBER_TUBE_OUTER_MM, FRAME_TUBE_WALL_MM), c.ALUMINUM)

