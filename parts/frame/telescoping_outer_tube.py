from config import colors as c
from config.dimensions import FRAME_TUBE_OUTER_MM, FRAME_TUBE_WALL_MM
from lib.geometry import colorize, tube_x


def make_telescoping_outer_tube(length=360.0, outer=FRAME_TUBE_OUTER_MM, wall=FRAME_TUBE_WALL_MM):
    return colorize(tube_x(length, outer, wall), c.ALUMINUM)

