from build123d import Cylinder

from config import colors as c
from config.dimensions import MAGNETIC_MOUNT_DIAMETER_MM, MAGNETIC_MOUNT_HEIGHT_MM
from lib.geometry import colorize


def make_magnetic_mount_point():
    return colorize(Cylinder(MAGNETIC_MOUNT_DIAMETER_MM / 2.0, MAGNETIC_MOUNT_HEIGHT_MM), c.MAGNET_DARK)

