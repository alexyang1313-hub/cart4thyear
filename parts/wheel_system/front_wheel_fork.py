from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM, WHEEL_DIAMETER_MM, WHEEL_WIDTH_MM
from lib.geometry import colorize, cyl_y, named_compound


def make_front_wheel_fork():
    leg_h = WHEEL_DIAMETER_MM * 0.56
    side_y = WHEEL_WIDTH_MM / 2.0 + 16.0
    parts = [
        Pos(0, -side_y, leg_h / 2.0) * Box(24.0, 8.0, leg_h),
        Pos(0, side_y, leg_h / 2.0) * Box(24.0, 8.0, leg_h),
        Pos(0, 0, leg_h + 8.0) * Box(60.0, WHEEL_WIDTH_MM + 48.0, 16.0),
        Pos(0, 0, 0) * cyl_y(AXLE_DIAMETER_MM / 2.0 + 1.0, WHEEL_WIDTH_MM + 58.0),
    ]
    return colorize(named_compound(parts), c.DARK_ALUMINUM)

