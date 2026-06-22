from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, cyl_z, named_compound


def make_floor_latch():
    """Quarter-turn/over-center floor latch placeholder with access knob."""
    return named_compound(
        [
            colorize(Box(42.0, 16.0, 7.0), c.DARK_ALUMINUM),
            colorize(Pos(0, 0, 8.0) * cyl_z(9.0, 7.0), c.SAFETY_ORANGE),
            colorize(Pos(18.0, 0, 2.0) * Box(28.0, 8.0, 4.0), c.SAFETY_ORANGE),
        ]
    )

