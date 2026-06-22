from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, named_compound


def make_usb_dock_enclosure():
    body = Box(110.0, 58.0, 42.0)
    ports = [
        Pos(-18.0, -30.0, 4.0) * Box(18.0, 3.0, 9.0),
        Pos(18.0, -30.0, 4.0) * Box(18.0, 3.0, 9.0),
    ]
    return colorize(named_compound([body, *ports]), c.ELECTRONICS_GRAY)

