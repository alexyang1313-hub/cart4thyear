from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, cyl_z


def make_quarter_turn_latch():
    base = cyl_z(10.0, 4.0)
    tab = Pos(0, 0, 3.0) * Box(34.0, 8.0, 4.0)
    slot = Pos(0, 0, 6.0) * Box(18.0, 3.0, 2.0)
    return colorize(Compound(children=[base, tab, slot]), c.SAFETY_ORANGE)

