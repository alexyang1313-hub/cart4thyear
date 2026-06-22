from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, cyl_z, named_compound


def make_emergency_stop():
    return named_compound(
        [
            colorize(cyl_z(14.0, 8.0), c.GRAPHITE),
            colorize(Pos(0, 0, 9.0) * cyl_z(12.0, 10.0), c.SAFETY_RED),
        ]
    )
