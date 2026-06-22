from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, cyl_z, named_compound


def make_handle_yoke():
    parts = [
        Box(96.0, 18.0, 16.0),
        Pos(-44.0, 0, -18.0) * Box(14.0, 14.0, 40.0),
        Pos(44.0, 0, -18.0) * Box(14.0, 14.0, 40.0),
        Pos(0, 0, -38.0) * cyl_z(6.0, 18.0),
    ]
    return colorize(named_compound(parts), c.DARK_ALUMINUM)

