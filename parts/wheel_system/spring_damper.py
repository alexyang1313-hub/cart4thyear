from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import SPRING_DAMPER_LENGTH_MM
from lib.geometry import colorize, cyl_z, named_compound


def make_spring_damper():
    return named_compound(
        [
            colorize(cyl_z(5.0, SPRING_DAMPER_LENGTH_MM), c.STAINLESS),
            colorize(Pos(0, 0, SPRING_DAMPER_LENGTH_MM / 2.0 - 8.0) * cyl_z(12.0, 10.0), c.GRAPHITE),
            colorize(Pos(0, 0, -SPRING_DAMPER_LENGTH_MM / 2.0 + 8.0) * cyl_z(12.0, 10.0), c.GRAPHITE),
        ]
    )
