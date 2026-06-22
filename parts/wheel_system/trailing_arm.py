from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM, TRAILING_ARM_LENGTH_MM
from lib.geometry import colorize, cyl_y


def make_trailing_arm():
    arm = Box(TRAILING_ARM_LENGTH_MM, 22.0, 16.0)
    pivot = Pos(TRAILING_ARM_LENGTH_MM / 2.0, 0, 0) * cyl_y(AXLE_DIAMETER_MM / 2.0 + 3.0, 28.0)
    axle = Pos(-TRAILING_ARM_LENGTH_MM / 2.0, 0, 0) * cyl_y(AXLE_DIAMETER_MM / 2.0 + 3.0, 28.0)
    return colorize(Compound(children=[arm, pivot, axle]), c.DARK_ALUMINUM)

