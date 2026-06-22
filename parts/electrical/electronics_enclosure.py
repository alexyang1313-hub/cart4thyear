from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, cyl_z, named_compound


def make_electronics_enclosure():
    body = Box(ELECTRONICS_BOX_LENGTH_MM, ELECTRONICS_BOX_WIDTH_MM, ELECTRONICS_BOX_HEIGHT_MM)
    lid = Pos(0, 0, ELECTRONICS_BOX_HEIGHT_MM / 2.0 + 3.0) * Box(
        ELECTRONICS_BOX_LENGTH_MM + 10.0, ELECTRONICS_BOX_WIDTH_MM + 10.0, 6.0
    )
    bosses = [
        Pos(x, y, ELECTRONICS_BOX_HEIGHT_MM / 2.0 + 7.0) * cyl_z(4.0, 6.0)
        for x in (-58.0, 58.0)
        for y in (-32.0, 32.0)
    ]
    return colorize(named_compound([body, lid, *bosses]), c.ELECTRONICS_GRAY)

