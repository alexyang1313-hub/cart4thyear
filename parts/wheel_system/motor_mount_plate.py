from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM
from lib.geometry import colorize, cyl_y


def make_motor_mount_plate():
    plate = Box(88.0, 8.0, 92.0) - cyl_y(AXLE_DIAMETER_MM / 2.0 + 1.0, 10.0)
    for z in (-28.0, 28.0):
        for x in (-24.0, 24.0):
            plate = plate - Pos(x, 0, z) * cyl_y(3.3, 10.0)
    return colorize(plate, c.DARK_ALUMINUM)

