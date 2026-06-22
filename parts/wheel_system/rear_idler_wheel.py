from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM, WHEEL_WIDTH_MM
from lib.geometry import colorize, cyl_y, named_compound
from parts.wheel_system.tire import make_tire
from parts.wheel_system.wheel_rim import make_wheel_rim


def make_rear_idler_wheel():
    return named_compound(
        [
            make_tire(),
            make_wheel_rim(145.0),
            colorize(cyl_y(AXLE_DIAMETER_MM / 2.0, WHEEL_WIDTH_MM + 42.0), c.STAINLESS),
        ]
    )
