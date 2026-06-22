from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM
from lib.geometry import colorize, cyl_y


def make_suspension_pivot_bracket():
    bracket = Box(62.0, 34.0, 48.0) - cyl_y(AXLE_DIAMETER_MM / 2.0 + 1.0, 40.0)
    mount = Pos(0, 0, 26.0) * Box(78.0, 42.0, 8.0)
    return colorize(Compound(children=[bracket, mount]), c.DARK_ALUMINUM)

