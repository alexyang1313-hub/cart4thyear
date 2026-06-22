from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import MOTOR_CABLE_LOOP_RADIUS_MM
from lib.geometry import colorize, named_compound


def make_motor_cable_strain_relief():
    return named_compound(
        [
            colorize(Box(18.0, 10.0, 14.0), c.GRAPHITE),
            colorize(Rot(90, 0, 0) * Torus(MOTOR_CABLE_LOOP_RADIUS_MM, 2.5), c.GRAPHITE),
        ]
    )

