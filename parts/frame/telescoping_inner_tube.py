from config import colors as c
from config.dimensions import INNER_SLIDER_TUBE_OUTER_MM, INNER_SLIDER_WALL_MM
from lib.geometry import colorize, tube_x


def make_telescoping_inner_tube(length=260.0, outer=INNER_SLIDER_TUBE_OUTER_MM, wall=INNER_SLIDER_WALL_MM):
    return colorize(tube_x(length, outer, wall), c.DARK_ALUMINUM)

