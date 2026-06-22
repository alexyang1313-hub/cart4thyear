from config import colors as c
from lib.geometry import colorize, cyl_z


def make_elastomer_bump_stop():
    return colorize(cyl_z(12.0, 18.0), c.BLACK_RUBBER)

