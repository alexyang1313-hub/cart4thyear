from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import PIN_DIAMETER_MM
from lib.geometry import colorize, cyl_y


def make_locking_pin(length=78.0):
    pin = cyl_y(PIN_DIAMETER_MM / 2.0, length)
    head = Pos(0, -length / 2.0 - 4.0, 0) * cyl_y(7.0, 8.0)
    ring = Pos(0, length / 2.0 + 3.0, 0) * (
        Rot(90, 0, 0) * (Torus(10.0, 1.0))
    )
    return colorize(Compound(children=[pin, head, ring]), c.STAINLESS)

