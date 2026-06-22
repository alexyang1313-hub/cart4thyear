from build123d import Cylinder

from config import colors as c
from lib.geometry import colorize


def make_waterproof_grommet():
    return colorize(Cylinder(10.0, 6.0), c.BLACK_RUBBER)

