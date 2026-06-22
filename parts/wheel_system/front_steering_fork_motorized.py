from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM, WHEEL_DIAMETER_MM, WHEEL_WIDTH_MM
from lib.geometry import colorize, cyl_y, cyl_z, named_compound


def make_front_steering_fork_motorized():
    leg_h = WHEEL_DIAMETER_MM * 0.58
    side_y = WHEEL_WIDTH_MM / 2.0 + 22.0
    parts = [
        Pos(0, -side_y, leg_h / 2.0) * Box(30.0, 8.0, leg_h),
        Pos(0, side_y, leg_h / 2.0) * Box(30.0, 8.0, leg_h),
        Pos(0, 0, leg_h + 10.0) * Box(70.0, WHEEL_WIDTH_MM + 58.0, 18.0),
        Pos(0, 0, leg_h + 34.0) * cyl_z(9.0, 58.0),
        Pos(0, 0, 0) * cyl_y(AXLE_DIAMETER_MM / 2.0 + 1.0, WHEEL_WIDTH_MM + 70.0),
    ]
    return colorize(named_compound(parts), c.DARK_ALUMINUM)

