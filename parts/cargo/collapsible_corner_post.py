from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import CORNER_POST_HEIGHT_COLLAPSED_MM, CORNER_POST_HEIGHT_DEPLOYED_MM, TOP_RAIL_TUBE_MM
from lib.geometry import colorize, tube_z


def make_collapsible_corner_post(deployed=True):
    height = CORNER_POST_HEIGHT_DEPLOYED_MM if deployed else CORNER_POST_HEIGHT_COLLAPSED_MM
    outer = tube_z(height, TOP_RAIL_TUBE_MM, 2.0)
    pin = Pos(0, 0, height * 0.55) * Box(28.0, 6.0, 8.0)
    return colorize(Compound(children=[outer, pin]), c.DARK_ALUMINUM)

